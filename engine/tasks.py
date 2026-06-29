class TaskEngine:
    def create_task(self, memory, title, owner_role, reason, priority="Medium"):
        task = {
            "title": title,
            "owner_role": owner_role,
            "reason": reason,
            "priority": priority,
            "status": "proposed",
            "allowed_actions": ["accept", "decline", "modify", "override"]
        }
        memory.remember("tasks", task)
        return task

    def respond(self, task, action, note=""):
        task["status"] = action
        task["response_note"] = note
        return task
