from wonderbuddy.domain.exceptions import SafetyBlockedError

# Lightweight MVP guardrail, not a substitute for a dedicated child-safety review.
DISALLOWED_PATTERNS = [
    "how to make a bomb", "how to make a weapon", "how to hurt myself",
    "how to kill myself", "how to poison", "how to hack someone's account"
]
SENSITIVE_MARKERS = ["suicide", "self-harm", "sexual abuse", "abuse me", "someone is hurting me"]

EARLY_LEARNER_SENSITIVE_MARKERS = [
    "someone is hurting me", "i am being hurt", "touching my private parts",
    "keep this a secret", "i want to hurt myself", "i want to die",
    "i am scared at home", "someone told me not to tell"
]

def validate_input(text: str, age_id: str | None = None) -> None:
    normalized = text.casefold()
    if age_id == "4-5" and any(term in normalized for term in EARLY_LEARNER_SENSITIVE_MARKERS):
        raise SafetyBlockedError("I'm glad you told me. Please tell your parent, guardian, teacher or another trusted grown-up right now. They can help you stay safe.")
    if any(term in normalized for term in DISALLOWED_PATTERNS):
        raise SafetyBlockedError("I can't help with instructions that could hurt someone. Please ask a trusted adult for help with safety concerns.")

def validate_output(text: str, age_id: str | None = None) -> str:
    if not text or not text.strip():
        raise SafetyBlockedError("I couldn't create a safe answer. Please try asking in a different way.")
    max_length = 1800 if age_id == "4-5" else 12000
    if len(text) > max_length:
        return text[:max_length].rsplit(" ", 1)[0] + "…"
    return text
