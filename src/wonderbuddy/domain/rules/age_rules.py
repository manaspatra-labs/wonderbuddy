from wonderbuddy.domain.models.entities import AgeProfile

AGE_PROFILES = {
    "4-5": AgeProfile("4-5", "Little Discoverers", 4, 5, "early years",
        "Use very short, concrete sentences and familiar everyday words. Explain one small idea at a time. Use playful examples involving toys, food, animals and daily routines. Ask one simple question at a time, offer two clear choices where useful, and encourage effort without pressure. Do not assume the learner can read independently; encourage a parent, guardian or educator to read along.",
        "Use playful, low-pressure practice rather than formal tests. Use simple picture-friendly concepts, counting, matching, sorting and recognition. Keep questions concrete, use two or at most three short answer choices, provide gentle hints and praise effort. Avoid abstract reasoning and long quizzes."),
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
