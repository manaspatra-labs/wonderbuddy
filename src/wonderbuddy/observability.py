"""Privacy-conscious Langfuse observability helpers for WonderBuddy.

Only operation names, model metadata, token counts, timings and status are sent.
Prompts, learner messages, generated answers, owner IDs and conversation IDs are
intentionally excluded from telemetry.
"""
from __future__ import annotations

import logging
import os
from contextlib import contextmanager
from functools import wraps
from typing import Any, Callable, Iterator

logger = logging.getLogger(__name__)


class Observability:
    """Optional Langfuse client. The application remains usable when disabled."""

    def __init__(self, settings: Any | None = None):
        self.client = None

        public_key = getattr(settings, "langfuse_public_key", "") if settings else ""
        secret_key = getattr(settings, "langfuse_secret_key", "") if settings else ""
        base_url = getattr(
            settings, "langfuse_base_url", "https://jp.cloud.langfuse.com"
        ) if settings else "https://jp.cloud.langfuse.com"

        # Do not initialize Langfuse unless both credentials are configured.
        if not public_key or not secret_key:
            logger.info("Langfuse observability is disabled (credentials not configured).")
            return

        # Pydantic Settings reads .env but does not export values to os.environ.
        # The Langfuse SDK reads environment variables, so bridge them here.
        os.environ["LANGFUSE_PUBLIC_KEY"] = public_key
        os.environ["LANGFUSE_SECRET_KEY"] = secret_key
        os.environ["LANGFUSE_BASE_URL"] = base_url

        try:
            from langfuse import get_client

            self.client = get_client()
            logger.info("Langfuse observability initialized.")
        except Exception as exc:  # Observability must never prevent app startup.
            logger.warning(
                "Langfuse initialization failed; continuing without telemetry (%s).",
                type(exc).__name__,
            )
            self.client = None

    @property
    def enabled(self) -> bool:
        return self.client is not None

    @contextmanager
    def operation(
        self, name: str, metadata: dict[str, Any] | None = None
    ) -> Iterator[Any | None]:
        """Create a request/operation span without capturing its inputs or outputs."""
        if not self.client:
            yield None
            return

        with self.client.start_as_current_observation(
            as_type="span",
            name=name,
            metadata=metadata or {"application": "WonderBuddy"},
        ) as span:
            yield span

    @contextmanager
    def generation(
        self,
        name: str,
        model: str,
        model_parameters: dict[str, Any] | None = None,
    ) -> Iterator[Any | None]:
        """Create a nested LLM generation observation."""
        if not self.client:
            yield None
            return

        with self.client.start_as_current_observation(
            as_type="generation",
            name=name,
            model=model,
            model_parameters=model_parameters or {},
            metadata={"provider": "groq"},
        ) as generation:
            yield generation

    @staticmethod
    def update(observation: Any | None, **values: Any) -> None:
        """Update an observation safely; telemetry errors must not break WonderBuddy."""
        if observation is None:
            return
        try:
            observation.update(**values)
        except Exception as exc:
            logger.warning(
                "Could not update Langfuse observation (%s).",
                type(exc).__name__,
            )

    def flush(self) -> None:
        """Flush pending telemetry (useful in scripts/tests, not per Streamlit rerun)."""
        if self.client:
            try:
                self.client.flush()
            except Exception as exc:
                logger.warning("Could not flush Langfuse telemetry (%s).", type(exc).__name__)


def observe_operation(name: str) -> Callable:
    """Decorate a service method with a privacy-safe root observation.

    The decorator deliberately does not serialize method arguments or results.
    """

    def decorator(function: Callable) -> Callable:
        @wraps(function)
        def wrapped(self, *args, **kwargs):
            observability = getattr(self, "observability", None)
            if observability is None or not observability.enabled:
                return function(self, *args, **kwargs)

            with observability.operation(name) as span:
                try:
                    result = function(self, *args, **kwargs)
                except Exception as exc:
                    observability.update(
                        span,
                        level="ERROR",
                        status_message=type(exc).__name__,
                    )
                    raise

                observability.update(span, output={"status": "success"})
                return result

        return wrapped

    return decorator
