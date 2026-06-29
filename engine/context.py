from dataclasses import dataclass, field
from typing import Any, Dict, List


@dataclass
class BusinessContext:
    organization_name: str | None = None
    industry: str | None = None
    structure_type: str | None = None
    people: List[Dict[str, Any]] = field(default_factory=list)
    knowledge: List[Dict[str, Any]] = field(default_factory=list)
    questions: List[Dict[str, Any]] = field(default_factory=list)
    decisions: List[Dict[str, Any]] = field(default_factory=list)

    def remember(self, fact_type: str, value: Any, confidence: float = 1.0):
        self.knowledge.append({
            "type": fact_type,
            "value": value,
            "confidence": confidence
        })

    def ask(self, question: str, reason: str, options: list[str] | None = None):
        q = {
            "question": question,
            "reason": reason,
            "options": options or [],
            "status": "open"
        }
        self.questions.append(q)
        return q
