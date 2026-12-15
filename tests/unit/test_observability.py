from contextlib import contextmanager

import pytest

from wonderbuddy.observability import Observability, observe_operation


def test_observability_is_disabled_without_credentials():
    observability = Observability()
    assert observability.enabled is False

    with observability.operation("test.operation") as span:
        assert span is None


def test_decorated_service_method_works_when_observability_disabled():
    class ExampleService:
        observability = Observability()

        @observe_operation("wonderbuddy.test.operation")
        def run(self, value):
            return value + 1

    assert ExampleService().run(4) == 5


def test_decorated_service_method_preserves_application_exceptions():
    class ExampleService:
        observability = Observability()

        @observe_operation("wonderbuddy.test.operation")
        def run(self):
            raise ValueError("expected test error")

    with pytest.raises(ValueError, match="expected test error"):
        ExampleService().run()
