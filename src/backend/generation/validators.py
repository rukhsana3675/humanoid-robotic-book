from typing import List
from models.chapter import ContentChunk

def validate_frontmatter(chunk: ContentChunk) -> bool:
    # Placeholder: In a real implementation, check if all required frontmatter fields are present and valid.
    return all([
        chunk.id, chunk.title, chunk.chapter_id, chunk.section,
        chunk.summary, chunk.keywords, chunk.canonical_excerpt, chunk.last_modified
    ])

def validate_token_count(content: str) -> bool:
    # Placeholder: In a real implementation, count tokens accurately.
    word_count = len(content.split())
    return 400 <= word_count <= 800

def validate_exercise_present(content: str) -> bool:
    # Placeholder: In a real implementation, check for an explicit exercise section.
    return "EXERCISE:" in content

def validate_unsafe_content(content: str) -> bool:
    # Placeholder: In a real implementation, use NLP/safety models to detect unsafe instructions.
    unsafe_keywords = ["explode", "malfunction", "override safety", "weaponize"]
    return not any(keyword in content.lower() for keyword in unsafe_keywords)

def validate_content_chunk(chunk: ContentChunk) -> bool:
    return all([
        validate_frontmatter(chunk),
        validate_token_count(chunk.content_markdown),
        validate_exercise_present(chunk.content_markdown),
        validate_unsafe_content(chunk.content_markdown)
    ])