from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from db.models import TextbookChapter as DBTextbookChapter
from models.chapter import TextbookChapter, ContentChunk

class ChapterService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_chapter(self, chapter: TextbookChapter) -> TextbookChapter:
        db_chapter = DBTextbookChapter(
            id=chapter.id,
            title=chapter.title,
            description=chapter.description
        )
        self.db.add(db_chapter)
        await self.db.commit()
        await self.db.refresh(db_chapter)
        return TextbookChapter(
            id=db_chapter.id,
            title=db_chapter.title,
            description=db_chapter.description,
            content_chunks_ids=[] # Initially empty
        )

    async def get_chapter(self, chapter_id: str) -> Optional[TextbookChapter]:
        result = await self.db.execute(
            select(DBTextbookChapter).filter(DBTextbookChapter.id == chapter_id)
        )
        db_chapter = result.scalars().first()
        if db_chapter:
            return TextbookChapter(
                id=db_chapter.id,
                title=db_chapter.title,
                description=db_chapter.description,
                content_chunks_ids=[] # Content chunks will be managed separately
            )
        return None

    async def list_chapters(self, skip: int = 0, limit: int = 100) -> List[TextbookChapter]:
        result = await self.db.execute(
            select(DBTextbookChapter).offset(skip).limit(limit)
        )
        return [
            TextbookChapter(
                id=db_chapter.id,
                title=db_chapter.title,
                description=db_chapter.description,
                content_chunks_ids=[]
            ) for db_chapter in result.scalars().all()
        ]

