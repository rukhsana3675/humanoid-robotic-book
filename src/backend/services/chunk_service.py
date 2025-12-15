import os
from typing import Optional, List
from models.chapter import ContentChunk
from core.errors import NotFoundException

class ChunkService:
    def __init__(self, base_dir: str = "content_chunks"):
        self.base_dir = base_dir
        os.makedirs(self.base_dir, exist_ok=True)

    async def _get_chunk_file_path(self, chapter_id: str, chunk_id: str) -> str:
        chapter_dir = os.path.join(self.base_dir, chapter_id)
        os.makedirs(chapter_dir, exist_ok=True)
        return os.path.join(chapter_dir, f"{chunk_id}.md")

    async def create_chunk(self, chunk: ContentChunk) -> ContentChunk:
        file_path = await self._get_chunk_file_path(chunk.chapter_id, chunk.id)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(chunk.content_markdown)
        return chunk

    async def get_chunk(self, chapter_id: str, chunk_id: str) -> Optional[ContentChunk]:
        file_path = await self._get_chunk_file_path(chapter_id, chunk_id)
        if not os.path.exists(file_path):
            raise NotFoundException(f"Content chunk {chunk_id} not found in chapter {chapter_id}")
        
        with open(file_path, "r", encoding="utf-8") as f:
            content_markdown = f.read()
        
        # Placeholder for actual metadata retrieval
        # In a real scenario, frontmatter would be parsed or metadata would come from DB
        return ContentChunk(
            id=chunk_id,
            title=f"Title for {chunk_id}",
            chapter_id=chapter_id,
            section="placeholder_section",
            summary="placeholder_summary",
            keywords=["placeholder"],
            canonical_excerpt="placeholder_excerpt",
            last_modified="2025-12-15",
            content_markdown=content_markdown
        )
