from engine.context import BusinessContext


class DecisionEngine:
    def recommend(self, context: BusinessContext, signal: dict):
        decision = {
            "title": signal.get("title", "Review business signal"),
            "reason": signal.get("reason", "Mountain Intelligence found something that may need attention."),
            "owner_role": signal.get("owner_role", "Manager"),
            "priority": signal.get("priority", "Medium"),
            "confidence": signal.get("confidence", 0.7),
            "status": "recommended",
            "allowed_actions": ["accept", "decline", "modify", "override"]
        }
        context.decisions.append(decision)
        return decision

    def override(self, context: BusinessContext, decision_index: int, reason: str):
        decision = context.decisions[decision_index]
        decision["status"] = "overridden"
        decision["override_reason"] = reason
        context.remember("override_lesson", {
            "decision": decision["title"],
            "reason": reason
        }, 1.0)
        return decision
