from wonderbuddy.domain.models.entities import AgeProfile

AGE_PROFILES = {
    "6-8": AgeProfile("6-8", "Young Explorers", 6, 8, "early primary",
        "Use very simple words, short sentences, concrete examples and a warm encouraging tone. Explain one idea at a time.",
        "Use familiar concepts and simple recall questions with clear choices."),
    "9-12": AgeProfile("9-12", "Curious Explorers", 9, 12, "upper primary",
        "Use clear language, explain new terms, give relatable examples and build understanding step by step.",
        "Use a mix of recall and basic reasoning questions."),
    "13-16": AgeProfile("13-16", "Young Thinkers", 13, 16, "secondary",
        "Use age-appropriate subject terminology, deeper explanations, evidence and practical examples without assuming adult expertise.",
        "Use conceptual, application and reasoning questions.")
}

def get_age_profile(age_id: str) -> AgeProfile:
    try:
        return AGE_PROFILES[age_id]
    except KeyError as exc:
        raise ValueError(f"Unsupported age group: {age_id}") from exc

def is_topic_eligible(topic: dict, age_id: str) -> bool:
    return age_id in topic.get("age_groups", [])
