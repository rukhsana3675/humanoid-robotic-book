from typing import List, Optional
from models.chatbot import ChatbotQuery, ChatbotResponse
import uuid

class ChatbotSessionService:
    def __init__(self):
        # Placeholder for actual database/storage integration
        self.sessions: Dict[str, List[Dict]] = {} # session_id -> list of query/response pairs

    async def save_interaction(self, session_id: str, query: ChatbotQuery, response: ChatbotResponse):
        if session_id not in self.sessions:
            self.sessions[session_id] = []
        self.sessions[session_id].append({"query": query.dict(), "response": response.dict()})
        # In a real implementation, this would save to a database.

    async def get_session_history(self, session_id: str) -> List[Dict]:
        return self.sessions.get(session_id, [])
