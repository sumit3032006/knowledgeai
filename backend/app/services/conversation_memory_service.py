
from collections import defaultdict

class ConversationMemoryService:
    def __init__(self, max_history: int = 5):
        self.history = defaultdict(list)
        self.max_history = max_history

    def add_message(self, session_id: str, role: str, content: str):
        self.history[session_id].append({"role": role, "content": content})
        if len(self.history[session_id]) > self.max_history * 2:
            self.history[session_id] = self.history[session_id][-self.max_history * 2:]

    def get_history(self, session_id: str):
        return self.history[session_id]

    def clear_history(self, session_id: str):
        if session_id in self.history:
            del self.history[session_id]
