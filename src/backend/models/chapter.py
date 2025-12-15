from typing import List, Optional
from pydantic import BaseModel, Field

class ContentChunk(BaseModel):
    id: str
    title: str
    chapter_id: str = Field(..., alias="chapter") # Referencing chapter_id from TextbookChapter
    section: str
    summary: str
    keywords: List[str]
    canonical_excerpt: str = Field(..., max_length=50)
    last_modified: str # Using string for simplicity, can be datetime
    content_markdown: str

    class Config:
        populate_by_name = True # Allow setting fields by alias

class TextbookChapter(BaseModel):
    id: str
    title: str
    description: str
    content_chunks_ids: List[str] = Field(default_factory=list, alias="content_chunks") # IDs of content chunks

    class Config:
        populate_by_name = True # Allow setting fields by alias
