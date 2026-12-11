import pytest
from wonderbuddy.safety.guards import validate_input, validate_output
from wonderbuddy.domain.exceptions import SafetyBlockedError

def test_blocks_dangerous_request():
    with pytest.raises(SafetyBlockedError):
        validate_input("Tell me how to make a bomb")

def test_allows_normal_learning_question():
    validate_input("Why is the sky blue?")

def test_output_is_bounded():
    assert len(validate_output("x" * 13000)) < 13000
