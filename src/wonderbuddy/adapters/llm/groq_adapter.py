import json
from groq import Groq
from groq import APIConnectionError, APITimeoutError, RateLimitError, APIStatusError
from wonderbuddy.domain.exceptions import ProviderError, ProviderNotConfiguredError

class GroqAdapter:
    def __init__(self, api_key: str, model: str, timeout: int = 30, max_tokens: int = 900):
        if not api_key:
            raise ProviderNotConfiguredError("Groq API key is not configured. Add GROQ_API_KEY to .env or Streamlit secrets.")
        self.client = Groq(api_key=api_key, timeout=timeout, max_retries=1)
        self.model = model
        self.max_tokens = max_tokens

    def _complete(self, messages):
        try:
            result = self.client.chat.completions.create(
                model=self.model, messages=messages, temperature=0.5,
                max_tokens=self.max_tokens
            )
            return result.choices[0].message.content or ""
        except RateLimitError as exc:
            raise ProviderError("The AI service is busy or its rate limit was reached. Please wait and try again.") from exc
        except (APITimeoutError, APIConnectionError) as exc:
            raise ProviderError("The AI service could not be reached. Check your connection and try again.") from exc
        except APIStatusError as exc:
            raise ProviderError(f"The AI service returned an error (HTTP {exc.status_code}). Please try again later.") from exc
        except Exception as exc:
            raise ProviderError("The AI service could not complete this request. Please try again.") from exc

    def generate(self, system_prompt, history, user_message):
        messages = [{"role":"system","content":system_prompt}]
        for turn in history[-12:]:
            if turn.role in ("user", "assistant"):
                messages.append({"role":turn.role,"content":turn.content})
        messages.append({"role":"user","content":user_message})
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
            {"role":"system","content":system_prompt},
            {"role":"user","content":instructions}
        ])
