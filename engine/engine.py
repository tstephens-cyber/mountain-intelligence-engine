from engine.context import BusinessContext
from engine.discovery import DiscoveryEngine
from engine.decision_engine import DecisionEngine
from engine.conversation import ConversationEngine
from engine.memory import BusinessMemory
from engine.organization import OrganizationEngine
from engine.tasks import TaskEngine
from engine.brain import MountainBrain


class MountainIntelligenceEngine:
    def __init__(self):
        self.context = BusinessContext()
        self.discovery = DiscoveryEngine()
        self.decisions = DecisionEngine()
        self.conversation = ConversationEngine()
        self.memory = BusinessMemory()
        self.organization = OrganizationEngine()
        self.tasks = TaskEngine()
        self.brain = MountainBrain(self)

    def start(self):
        return self.conversation.opening_message()

    def learn_from_clues(self, clues: dict):
        result = self.discovery.analyze_document_clues(self.context, clues)

        if self.context.organization_name:
            self.memory.remember("organization", {
                "name": self.context.organization_name
            })

        return result

    def add_person(self, name, role, privileges=None):
        return self.organization.add_person(self.memory, name, role, privileges)

    def add_business_unit(self, name, unit_type, confidence=1.0):
        return self.organization.add_business_unit(self.memory, name, unit_type, confidence)

    def recommend(self, signal: dict):
        decision = self.decisions.recommend(self.context, signal)
        self.memory.remember("decisions", decision)
        return decision

    def create_task(self, title, owner_role, reason, priority="Medium"):
        return self.tasks.create_task(self.memory, title, owner_role, reason, priority)

    def process_evidence(self, evidence: dict):
        return self.brain.process_evidence(evidence)

    def daily_briefing(self):
        memory = self.memory.get()
        return {
            "organization": memory.get("organization", {}),
            "open_questions": memory.get("questions", []),
            "people": memory.get("people", []),
            "business_units": memory.get("business_units", []),
            "observations": memory.get("observations", []),
            "tasks": memory.get("tasks", []),
            "decisions": memory.get("decisions", []),
            "message": "Mountain Intelligence is building today's operating picture."
        }
