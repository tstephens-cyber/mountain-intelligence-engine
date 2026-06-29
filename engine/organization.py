class OrganizationEngine:
    def add_business_unit(self, memory, name, unit_type, confidence=1.0):
        unit = {
            "name": name,
            "type": unit_type,
            "confidence": confidence
        }
        memory.remember("business_units", unit)
        return unit

    def add_person(self, memory, name, role, privileges=None):
        person = {
            "name": name,
            "role": role,
            "privileges": privileges or []
        }
        memory.remember("people", person)
        return person
