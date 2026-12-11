"""Application use case for age-adaptive multiple-choice quizzes."""
import json
from wonderbuddy.application.prompts.composer import compose_prompt
from wonderbuddy.application.dto.quiz import QuizRequest, QuizResponse
from wonderbuddy.domain.models.entities import Quiz, QuizQuestion
from wonderbuddy.domain.rules.age_rules import get_age_profile
from wonderbuddy.safety.guards import validate_output

class QuizService:
    def __init__(self, llm):
        self.llm = llm

    def create_quiz(self, request: QuizRequest) -> QuizResponse:
        if not 3 <= request.question_count <= 8:
            raise ValueError("Quiz question count must be between 3 and 8.")
        profile = get_age_profile(request.age_id)
        prompt = compose_prompt(profile, request.subject, request.topic, request.preferences) + "\n" + profile.quiz_guidance
        raw = validate_output(self.llm.generate_quiz(prompt, request.topic["name"], request.question_count))
        try:
            payload = json.loads(raw)
            questions = []
            for q in payload["questions"][:request.question_count]:
                options = q["options"]
                idx = int(q["correct_index"])
                if len(options) < 2 or idx < 0 or idx >= len(options):
                    raise ValueError("Invalid quiz options")
                questions.append(QuizQuestion(q["question"], options, idx,
                    q.get("hint", "Think about the topic."),
                    q.get("explanation", "Review the explanation and try again.")))
            if not questions:
                raise ValueError("No quiz questions")
            quiz = Quiz(payload.get("title", f"{request.topic['name']} Quiz"), questions,
                        getattr(self.llm, "provider_name", "groq"), self.llm.model)
            return QuizResponse(quiz)
        except (KeyError, TypeError, ValueError, json.JSONDecodeError) as exc:
            raise ValueError("The AI returned a quiz in an unexpected format. Please generate it again.") from exc
