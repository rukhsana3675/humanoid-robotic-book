# Implementation Plan: Textbook Generation

**Branch**: `002-textbook-generation` | **Date**: 2025-12-15 | **Spec**: specs/002-textbook-generation/spec.md
**Input**: Feature specification from `/specs/002-textbook-generation/spec.md`

## Summary

This plan outlines the implementation of an AI-assisted textbook generation system for "Physical AI & Humanoid Robotics" targeted at undergraduate university students. The system will generate structured Markdown content from a hybrid source (general AI knowledge and curated documents) and provide an embedded RAG chatbot that answers questions exclusively from the textbook content. Automated deployment to GitHub Pages will ensure content is always up-to-date.

## Technical Context

**Language/Version**: Python (for FastAPI backend), TypeScript/JavaScript (for Docusaurus frontend)  
**Primary Dependencies**: FastAPI, OpenAI (for AI generation/RAG), Qdrant (vector database), Neon (PostgreSQL database), Docusaurus (frontend framework), GitHub Actions (CI/CD)  
**Storage**: Qdrant (for vector embeddings/RAG knowledge base), Neon (PostgreSQL for metadata, user data, etc.)  
**Testing**: Refer to [research.md](./research.md) for detailed testing strategies.  
**Target Platform**: Linux server (for backend services), Web browser (for Docusaurus frontend), GitHub Pages (deployment target)
**Project Type**: Full-stack web application  
**Performance Goals**:
- 95% of user queries to the chatbot receive a relevant answer with correct citations in under 3 seconds.
- CI/CD pipeline successfully deploys the textbook to GitHub Pages within 5 minutes of a merge to the main branch.
**Constraints**:
- All generated content MUST adhere to the "Core Rules", "Writing Rules", and "RAG Chatbot Rules" defined in the project constitution.
- No unsafe robotics instructions will be generated or provided.
- Content chunk size ~400–800 tokens.
- Each content chunk must include an EXERCISE.
- `canonical_excerpt` ≤ 50 words.
- Chatbot answers only from book content and cites chapter/section.
- Chatbot keeps answers short (≤120 tokens).
**Scale/Scope**: Generation and maintenance of a comprehensive textbook on Physical AI & Humanoid Robotics for University Students (undergraduate).

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **Core Rules**: ✅ The plan adheres to writing the book in small markdown chunks, requiring frontmatter, concise text, chatbot citing sources, no unsafe instructions, and content generation for Spec-Kit/Claude Code.
- **Deliverables**: ✅ The plan explicitly aims to produce a Docusaurus book, FastAPI+OpenAI+Qdrant+Neon backend, embedded chat widget, and GitHub Pages deployment + CI.
- **File Layout**: ✅ The plan's proposed outputs (docs, specs, backend, workflows) align with the constitution's file layout.
- **Writing Rules**: ✅ The plan incorporates the chunk size, paragraph count, EXERCISE requirement, canonical_excerpt length, and no duplication principles.
- **RAG Chatbot Rules**: ✅ The plan specifies the chatbot will answer only from the book, cite sources, politely refuse out-of-scope queries, and keep answers short, while adhering to safe and ethical robotics.

## Project Structure

### Documentation (this feature)

```text
specs/002-textbook-generation/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
/docs/
/spec/
/src/backend/
/scripts/
/.github/workflows/
CONSTITUTION.md
```

**Structure Decision**: The project structure is defined by the constitution.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| null      | null       | null                                |