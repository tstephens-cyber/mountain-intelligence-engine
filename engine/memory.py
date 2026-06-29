import json
from pathlib import Path
from datetime import datetime


class BusinessMemory:
    def __init__(self, path="memory/business_memory.json"):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.data = self._load()

    def _load(self):
        if self.path.exists():
            return json.loads(self.path.read_text())
        return {
            "organization": {},
            "people": [],
            "business_units": [],
            "kpis": [],
            "rules": [],
            "decisions": [],
            "tasks": [],
            "lessons": [],
            "updated_at": None
        }

    def save(self):
        self.data["updated_at"] = datetime.utcnow().isoformat()
        self.path.write_text(json.dumps(self.data, indent=2))
        return self.data

    def remember(self, category, value):
        if category not in self.data:
            self.data[category] = []
        if isinstance(self.data[category], list):
            self.data[category].append(value)
        elif isinstance(self.data[category], dict):
            self.data[category].update(value)
        return self.save()

    def get(self, category=None):
        return self.data.get(category) if category else self.data
