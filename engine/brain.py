from datetime import datetime


class MountainBrain:
    """
    Mountain Intelligence Brain v0.1

    Purpose:
    Turn evidence into questions, decisions, tasks, and memory.

    Core loop:
    observe -> ask -> learn -> decide -> execute -> remember
    """

    def __init__(self, engine):
        self.engine = engine

    def observe(self, evidence):
        observation = {
            "type": evidence.get("type", "unknown"),
            "title": evidence.get("title", "New business evidence"),
            "details": evidence.get("details", {}),
            "confidence": evidence.get("confidence", 0.5),
            "created_at": datetime.utcnow().isoformat()
        }

        self.engine.memory.remember("observations", observation)
        return observation

    def ask_questions(self, observation):
        questions = []

        details = observation.get("details", {})

        if "business_units" in details and not details.get("business_unit_type"):
            questions.append({
                "question": "What type of business units are these?",
                "reason": "I found named business units, but I should not assume they are branches.",
                "options": ["Branches", "Departments", "Regions", "Companies", "Support Units", "Something else"],
                "status": "open"
            })

        if "metric" in details and not details.get("metric_definition"):
            questions.append({
                "question": f"How should I define {details.get('metric')} for this business?",
                "reason": "A metric was found, but I need the business definition before using it for decisions.",
                "options": [],
                "status": "open"
            })

        for q in questions:
            self.engine.memory.remember("questions", q)

        return questions

    def learn(self, fact_type, value, confidence=1.0):
        fact = {
            "type": fact_type,
            "value": value,
            "confidence": confidence,
            "learned_at": datetime.utcnow().isoformat()
        }
        self.engine.memory.remember("facts", fact)
        return fact

    def decide(self, observation):
        details = observation.get("details", {})
        decisions = []

        if details.get("metric") == "labor" and details.get("value", 0) > details.get("target", 22):
            gap = details["value"] - details.get("target", 22)
            decision = self.engine.recommend({
                "title": "Review labor pressure",
                "reason": f"Labor is {gap:.1f} points above target.",
                "owner_role": "Service Manager",
                "priority": "High",
                "confidence": observation.get("confidence", 0.7)
            })
            decisions.append(decision)

        if details.get("metric") == "ebitda" and details.get("value", 0) < details.get("target", 10):
            gap = details.get("target", 10) - details["value"]
            decision = self.engine.recommend({
                "title": "Protect EBITDA conversion",
                "reason": f"EBITDA is {gap:.1f} points below target.",
                "owner_role": "Branch Manager",
                "priority": "High",
                "confidence": observation.get("confidence", 0.7)
            })
            decisions.append(decision)

        return decisions

    def assign_tasks(self, decisions):
        tasks = []
        for decision in decisions:
            task = self.engine.create_task(
                title=decision["title"],
                owner_role=decision["owner_role"],
                reason=decision["reason"],
                priority=decision["priority"]
            )
            tasks.append(task)
        return tasks

    def process_evidence(self, evidence):
        observation = self.observe(evidence)
        questions = self.ask_questions(observation)
        decisions = self.decide(observation)
        tasks = self.assign_tasks(decisions)

        return {
            "observation": observation,
            "questions": questions,
            "decisions": decisions,
            "tasks": tasks,
            "message": "Evidence processed through Mountain Intelligence Brain."
        }
