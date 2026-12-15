import json
from groq import Groq
from groq import APIConnectionError, APITimeoutError, RateLimitError, APIStatusError
from wonderbuddy.domain.exceptions import ProviderError, ProviderNotConfiguredError
from wonderbuddy.observability import Observability


class GroqAdapter:
    def __init__(
        self,
        api_key: str,
        model: str,
        timeout: int = 30,
        max_tokens: int = 900,
        observability=None,
        input_usd_per_1m_tokens: float = 0.17,
        cached_input_usd_per_1m_tokens: float = 0.09,
        output_usd_per_1m_tokens: float = 0.36,
    ):
        if not api_key:
            raise ProviderNotConfiguredError(
                "Groq API key is not configured. Add GROQ_API_KEY to .env or Streamlit secrets."
            )
        self.client = Groq(api_key=api_key, timeout=timeout, max_retries=1)
        self.model = model
        self.max_tokens = max_tokens
        self.provider_name = "groq"
        self.observability = observability or Observability()
        self.input_usd_per_1m_tokens = input_usd_per_1m_tokens
        self.cached_input_usd_per_1m_tokens = cached_input_usd_per_1m_tokens
        self.output_usd_per_1m_tokens = output_usd_per_1m_tokens

    def _record_usage(self, generation, result):
        """Record provider-reported token counts and an explicitly configured cost estimate."""
        usage = getattr(result, "usage", None)
        if generation is None or usage is None:
            return

        prompt_tokens = int(getattr(usage, "prompt_tokens", 0) or 0)
        completion_tokens = int(getattr(usage, "completion_tokens", 0) or 0)
        total_tokens = int(
            getattr(usage, "total_tokens", prompt_tokens + completion_tokens) or 0
        )

        prompt_details = getattr(usage, "prompt_tokens_details", None)
        cached_tokens = int(getattr(prompt_details, "cached_tokens", 0) or 0)
        cached_tokens = min(cached_tokens, prompt_tokens)
        uncached_input_tokens = max(0, prompt_tokens - cached_tokens)

        input_cost = (
            uncached_input_tokens * self.input_usd_per_1m_tokens / 1_000_000
            + cached_tokens * self.cached_input_usd_per_1m_tokens / 1_000_000
        )
        output_cost = (
            completion_tokens * self.output_usd_per_1m_tokens / 1_000_000
        )
        cost_details = {
            "input": input_cost,
            "output": output_cost,
            "total": input_cost + output_cost,
        }

        self.observability.update(
            generation,
            model=getattr(result, "model", None) or self.model,
            output={"status": "success"},
            usage_details={
                "prompt_tokens": prompt_tokens,
                "completion_tokens": completion_tokens,
                "total_tokens": total_tokens,
            },
            cost_details=cost_details,
            metadata={
                "provider": "groq",
                "cached_input_tokens": cached_tokens,
                "cost_currency": "USD",
                "cost_is_estimate": True,
            },
        )

    def _mark_generation_error(self, generation, status):
        self.observability.update(
            generation,
            level="ERROR",
            status_message=status,
            output={"status": "error"},
        )

    def _complete(self, messages):
        with self.observability.generation(
            name="groq.chat.completions.create",
            model=self.model,
            model_parameters={
                "temperature": 0.5,
                "max_tokens": self.max_tokens,
            },
        ) as generation:
            try:
                result = self.client.chat.completions.create(
                    model=self.model,
                    messages=messages,
                    temperature=0.5,
                    max_tokens=self.max_tokens,
                )
                self._record_usage(generation, result)
                return result.choices[0].message.content or ""
            except RateLimitError as exc:
                self._mark_generation_error(generation, "rate_limit")
                raise ProviderError(
                    "The AI service is busy or its rate limit was reached. Please wait and try again."
                ) from exc
            except (APITimeoutError, APIConnectionError) as exc:
                self._mark_generation_error(generation, "connection_or_timeout")
                raise ProviderError(
                    "The AI service could not be reached. Check your connection and try again."
                ) from exc
            except APIStatusError as exc:
                self._mark_generation_error(generation, f"http_{exc.status_code}")
                raise ProviderError(
                    f"The AI service returned an error (HTTP {exc.status_code}). Please try again later."
                ) from exc
            except ProviderError:
                raise
            except Exception as exc:
                self._mark_generation_error(generation, "unexpected_provider_error")
                raise ProviderError(
                    "The AI service could not complete this request. Please try again."
                ) from exc

    def generate(self, system_prompt, history, user_message):
        messages = [{"role": "system", "content": system_prompt}]
        for turn in history[-12:]:
            if turn.role in ("user", "assistant"):
                messages.append({"role": turn.role, "content": turn.content})
        messages.append({"role": "user", "content": user_message})
        return self._complete(messages)

    def generate_quiz(self, system_prompt, topic, question_count, max_options=4):
        # Keep the provider's output contract aligned with the age-specific validator.
        max_options = max(2, min(int(max_options), 4))
        option_labels = ["A", "B", "C", "D"][:max_options]
        instructions = (
            f"Create exactly {question_count} multiple-choice questions about: {topic}. "
            f"Each question must have exactly {max_options} answer choices. "
            "Return ONLY valid JSON with shape: "
            f'{{"title":"...","questions":[{{"question":"...","options":{json.dumps(option_labels)},'
            f'"correct_index":0,"hint":"...","explanation":"..."}}]}}. '
            f"correct_index must be an integer from 0 to {max_options - 1}. "
            "Do not include markdown fences or text outside the JSON."
        )
        return self._complete([
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": instructions},
        ])
