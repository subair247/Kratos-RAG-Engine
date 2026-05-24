from typing import List, Dict, Any

class HistoryService:
    def __init__(self):
        self.sessions: Dict[str, List[Dict[str, str]]] = {}
        self.max_pairs = 4

    def append_message(self, session_id: str, role: str, content: str):
        if session_id not in self.sessions:
            self.sessions[session_id] = []
        self.sessions[session_id].append({"role": role, "content": content})
        
        if len(self.sessions[session_id]) > (self.max_pairs * 2):
            self.sessions[session_id] = self.sessions[session_id][-(self.max_pairs * 2):]

    def format_history_string(self, session_id: str) -> str:
        if session_id not in self.sessions or not self.sessions[session_id]:
            return "No prior conversation exchanges recorded."
            
        formatted_logs = []
        for exchange in self.sessions[session_id]:
            speaker = "User" if exchange["role"] == "user" else "Assistant"
            formatted_logs.append(f"{speaker}: {exchange['content']}")
            
        return "\n".join(formatted_logs)