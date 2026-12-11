from wonderbuddy.domain.exceptions import SafetyBlockedError

# Lightweight MVP guardrail, not a substitute for a dedicated child-safety review.
DISALLOWED_PATTERNS = [
    "how to make a bomb", "how to make a weapon", "how to hurt myself",
    "how to kill myself", "how to poison", "how to hack someone's account"
]
SENSITIVE_MARKERS = ["suicide", "self-harm", "sexual abuse", "abuse me", "someone is hurting me"]

def validate_input(text: str) -> None:
    normalized = text.casefold()
    if any(term in normalized for term in DISALLOWED_PATTERNS):
        raise SafetyBlockedError("I can't help with instructions that could hurt someone. Please ask a trusted adult for help with safety concerns.")

def validate_output(text: str) -> str:
    if not text or not text.strip():
        raise SafetyBlockedError("I couldn't create a safe answer. Please try asking in a different way.")
    if len(text) > 12000:
        return text[:12000] + "\n\n(Answer shortened.)"
    return text
