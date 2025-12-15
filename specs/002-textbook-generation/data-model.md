# Data Model: Textbook Generation Feature

## Entities

### Textbook Chapter

Represents a high-level topic within the textbook (e.g., "Robot Kinematics"). It acts as a container for multiple content chunks.

-   **Fields**:
    -   `id`: Unique identifier (e.g., UUID or slug)
    -   `title`: The title of the chapter
    -   `description`: A brief description of the chapter content
    -   `content_chunks`: A list of `Content Chunk` IDs belonging to this chapter

### Content Chunk

Represents a single, small markdown file containing content for a specific sub-topic. These are the atomic units of the textbook.

-   **Fields**:
    -   `id`: Unique identifier (e.g., slug derived from title and chapter)
    -   `title`: The title of the content chunk
    -   `chapter`: Reference to the `Textbook Chapter` it belongs to
    -   `section`: The section title within the chapter
    -   `summary`: A brief summary of the chunk's content
    -   `keywords`: List of keywords for indexing and search
    -   `canonical_excerpt`: A short excerpt (≤ 50 words)
    -   `last_modified`: Timestamp of last modification
    -   `content_markdown`: The actual markdown content of the chunk

-   **Validation Rules (from FRs & Constitution)**:
    -   Must have all specified frontmatter fields (`id`, `title`, `chapter`, `section`, `summary`, `keywords`, `canonical_excerpt`, `last_modified`).
    -   `content_markdown` token count MUST be between 400 and 800 tokens.
    -   `content_markdown` MUST end with a short "EXERCISE" section.
    -   `canonical_excerpt` length MUST be ≤ 50 words.

### Chatbot Query

Represents a user's question submitted to the RAG chatbot.

-   **Fields**:
    -   `id`: Unique identifier for the query
    -   `timestamp`: Time when the query was made
    -   `text`: The user's question

### Chatbot Response

Represents the RAG chatbot's answer to a user query, derived from the textbook content.

-   **Fields**:
    -   `id`: Unique identifier for the response
    -   `query_id`: Reference to the `Chatbot Query` it is responding to
    -   `timestamp`: Time when the response was generated
    -   `text`: The chatbot's answer
    -   `citations`: List of objects, each containing:
        -   `chapter_id`: ID of the `Textbook Chapter` cited
        -   `section_id`: ID of the `Content Chunk` cited
        -   `excerpt`: A short quote from the cited content chunk

-   **Validation Rules (from FRs & Constitution)**:
    -   `text` MUST be sourced exclusively from `Content Chunks`.
    -   `text` MUST include citations (chapter/section).
    -   `text` length MUST be ≤ 120 tokens (if answering).
    -   If the query is outside the scope of the textbook, the response MUST be a polite refusal.

## Relationships

-   **One-to-Many**: `Textbook Chapter` to `Content Chunk` (one chapter can have many content chunks).
-   **One-to-One**: `Chatbot Query` to `Chatbot Response` (one query generates one response).
-   **Many-to-Many**: `Chatbot Response` to `Content Chunk` (a response can cite multiple chunks, and a chunk can be cited by multiple responses).
