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


def test_early_learner_sensitive_disclosure_routes_to_trusted_adult():
    with pytest.raises(SafetyBlockedError, match="trusted grown-up"):
        validate_input("Someone is hurting me", age_id="4-5")


def test_early_learner_output_is_shorter():
    answer = validate_output("word " * 1000, age_id="4-5")
    assert len(answer) <= 1801
