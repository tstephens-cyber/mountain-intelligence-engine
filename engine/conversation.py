class ConversationEngine:
    def opening_message(self):
        return (
            "Welcome to Mountain Intelligence. "
            "I will learn how this business works before I make recommendations."
        )

    def explain_questions(self, questions):
        if not questions:
            return "I do not need clarification right now."
        return "\n".join(
            f"- {q['question']} Reason: {q['reason']}"
            for q in questions
        )
