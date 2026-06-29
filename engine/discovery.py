from engine.context import BusinessContext


class DiscoveryEngine:
    def analyze_document_clues(self, context: BusinessContext, clues: dict):
        observations = []

        if clues.get("organization_name"):
            context.organization_name = clues["organization_name"]
            context.remember("organization_name", clues["organization_name"], 0.9)
            observations.append(f"I found organization name: {clues['organization_name']}")

        possible_units = clues.get("possible_units", [])
        if possible_units:
            observations.append(f"I found {len(possible_units)} possible business units.")
            context.ask(
                "What are these business units?",
                "I found multiple named units, but I should not assume they are branches.",
                ["Branches", "Departments", "Regions", "Companies", "Something else"]
            )

        if not clues.get("organization_name"):
            context.ask(
                "What organization does this information belong to?",
                "I could not confidently identify the organization name.",
                []
            )

        return {
            "observations": observations,
            "questions": context.questions,
            "knowledge": context.knowledge
        }
