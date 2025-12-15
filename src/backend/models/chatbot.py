from typing import List, Dict, Optional
from pydantic import BaseModel, Field

class ChatbotQuery(BaseModel):
    id: str
    timestamp: str # Can be datetime
    text: str

class Citation(BaseModel):
    chapter_id: str
    section_id: str
    excerpt: str

class ChatbotResponse(BaseModel):
    id: str
    query_id: str
    timestamp: str # Can be datetime
    text: str
    citations: List[Citation]
