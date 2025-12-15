from fastapi import APIRouter, Depends, BackgroundTasks, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from db.database import get_db
from models.chapter import TextbookChapter
from services.chapter_service import ChapterService
from services.chunk_service import ChunkService
from generation.chapter_generator import ChapterGenerator
from core.errors import NotFoundException

router = APIRouter()

@router.post("/generate/chapter", status_code=202)
async def generate_chapter(
    topic: str,
    num_chunks: int = 3,
    chapter_id: Optional[str] = None,
    db: AsyncSession = Depends(get_db)
):
    chapter_generator = ChapterGenerator()
    chapter_service = ChapterService(db)
    chunk_service = ChunkService() # Assuming local file storage for chunks for now

    # Generate content
    generated_chapter_model, generated_chunks_models = await chapter_generator.generate_chapter_content(topic, num_chunks)
    
    # Store chapter metadata
    await chapter_service.create_chapter(generated_chapter_model)
    
    # Store content chunks
    for chunk_model in generated_chunks_models:
        await chunk_service.create_chunk(chunk_model)

    return {
        "message": "Chapter generation initiated",
        "chapter_id": generated_chapter_model.id,
        "status_link": f"/api/v1/chapter/{generated_chapter_model.id}/status"
    }

@router.get("/chapter/{chapter_id}/status")
async def get_chapter_status(chapter_id: str):
    # Placeholder for actual status retrieval logic
    # In a real scenario, this would query a database or a task queue
    # to determine the progress of chapter generation.
    return {
        "chapter_id": chapter_id,
        "status": "completed", # Placeholder status
        "progress": 100,      # Placeholder progress
        "generated_chunks": [] # Placeholder for list of generated chunk IDs
    }

@router.get("/chapter/{chapter_id}/chunk/{chunk_id}")
async def get_chapter_chunk(chapter_id: str, chunk_id: str):
    chunk_service = ChunkService()
    try:
        chunk = await chunk_service.get_chunk(chapter_id, chunk_id)
        return {"content": chunk.content_markdown}
    except NotFoundException as e:
        raise HTTPException(status_code=404, detail=e.message)

