<!--
**Sync Impact Report**

- **Version change:** none → 1.0.0
- **List of modified principles:**
    - `[PRINCIPLE_1_NAME]` → `I. Core Rules`
    - `[PRINCIPLE_2_NAME]` → `II. Deliverables`
    - `[PRINCIPLE_3_NAME]` → `III. File Layout`
    - `[PRINCIPLE_4_NAME]` → `IV. Writing Rules`
    - `[PRINCIPLE_5_NAME]` → `V. RAG Chatbot Rules`
- **Added sections:** none
- **Removed sections:** `[SECTION_2_NAME]`, `[SECTION_3_NAME]`
- **Templates requiring updates:**
    - ✅ `.specify/memory/constitution.md`
    - ✅ `.gemini/commands/sp.constitution.toml`
    - ✅ `.specify/templates/plan-template.md`
- **Follow-up TODOs:** none
-->
# Physical AI & Humanoid Robotics Textbook Constitution

<!--
- Version: 1.0.0
- Ratified: 2025-12-15
-->

## Core Principles

### I. Core Rules
- Write the book in small markdown chunks.
- Each file must have frontmatter: id, title, chapter, section, summary, keywords, canonical_excerpt, last_modified.
- Keep all text concise and non-repetitive.
- Chatbot must answer only from book content and cite chapter/section.
- No unsafe robotics instructions.
- All content must be easy for Spec-Kit to generate and Claude Code to edit.

### II. Deliverables
- Docusaurus book (markdown/MDX).
- Backend: FastAPI + OpenAI + Qdrant + Neon.
- Embedded chat widget inside the book.
- GitHub Pages deployment + CI.

### III. File Layout
- /docs/
- /spec/
- /src/backend/
- /scripts/
- /.github/workflows/
- CONSTITUTION.md

### IV. Writing Rules
- Chunk size ~400–800 tokens.
- 2–8 short paragraphs per chunk.
- 1 short EXERCISE at the end.
- canonical_excerpt ≤ 50 words.
- No duplication across chunks.

### V. RAG Chatbot Rules
- Answers only from book → cite chapter/section + excerpt.
- If outside scope → politely refuse.
- Keep answers short (≤120 tokens).
- Safe, ethical robotics only.

## Governance

All PRs/reviews must verify compliance with this constitution. Complexity must be justified.

**Version**: 1.0.0 | **Ratified**: 2025-12-15 | **Last Amended**: 2025-12-15
