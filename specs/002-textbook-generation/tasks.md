# Tasks: Textbook Generation

**Input**: Design documents from `/specs/002-textbook-generation/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Test tasks are NOT generated as TDD approach was not explicitly requested.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Frontend (Docusaurus)**: `/docs/`
- **Backend (FastAPI)**: `/src/backend/`
- **Shared Config/Workflows**: Repository root (`.github/workflows/`)

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create Docusaurus project structure in `/docs/`.
- [X] T002 Create FastAPI backend project structure in `/src/backend/`.
- [X] T003 Initialize Python environment and install FastAPI dependencies in `/src/backend/.`.
- [X] T004 Initialize Node.js environment and install Docusaurus dependencies in `/docs/`.
- [X] T005 Configure initial GitHub Actions workflows in `/.github/workflows/`.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T006 Implement basic configuration management for the backend (e.g., environment variables for API keys, database connections) in `/src/backend/core/config.py`.
- [X] T007 [P] Set up PostgreSQL (Neon) database connection and basic schema (for `Textbook Chapter` metadata) in `/src/backend/db/database.py` and `/src/backend/db/models.py`.
- [X] T008 [P] Integrate Qdrant vector database connection and initialization in `/src/backend/vector_db/qdrant_client.py`.
- [X] T009 [P] Implement OpenAI API client integration for AI generation and RAG in `/src/backend/llm/openai_client.py`.
- [X] T010 Configure error handling and logging infrastructure in `/src/backend/core/errors.py` and `/src/backend/core/logging.py`.
- [X] T011 Implement API routing and middleware structure in `/src/backend/main.py`.

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - AI-Assisted Chapter Generation (P1) 🎯 MVP

**Goal**: Enable content creators to initiate chapter generation, store contentChunks, and retrieve generation status/chunks.

**Independent Test**: Request generation of a single chapter topic, verify output files meet constitutional requirements (frontmatter, structure, size), and confirm chapter status/chunk retrieval via API.

### Implementation for User Story 1

- [X] T012 [P] [US1] Define Pydantic models for `Textbook Chapter` and `Content Chunk` (corresponding to `data-model.md`) in `/src/backend/models/chapter.py`.
- [X] T013 [US1] Implement service to manage `Textbook Chapter` creation and retrieval from PostgreSQL in `/src/backend/services/chapter_service.py`.
- [X] T014 [P] [US1] Implement service to manage `Content Chunk` storage and retrieval (Markdown files and metadata) in `/src/backend/services/chunk_service.py`.
- [X] T015 [US1] Implement AI content generation logic (hybrid approach) ensuring constitutional writing rules (token count, exercise, frontmatter) in `/src/backend/generation/chapter_generator.py` (depends on T009).
- [X] T016 [US1] Implement endpoint `/generate/chapter` (POST) to initiate chapter generation (refer to `contracts/openapi.yaml`) in `/src/backend/api/chapter_endpoints.py` (depends on T013, T015).
- [X] T017 [US1] Implement endpoint `/chapter/{chapter_id}/status` (GET) to retrieve chapter generation status (refer to `contracts/openapi.yaml`) in `/src/backend/api/chapter_endpoints.py`.
- [X] T018 [US1] Implement endpoint `/chapter/{chapter_id}/chunk/{chunk_id}` (GET) to retrieve content chunk (refer to `contracts/openapi.yaml`) in `/src/backend/api/chapter_endpoints.py`.

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Retrieval-Augmented Chatbot (P2)

**Goal**: Provide a RAG chatbot that answers user questions based exclusively on textbook content with citations.

**Independent Test**: Load a generated textbook into Qdrant, ask questions via the chatbot API, and verify answers are correct, cited, and out-of-scope questions are refused.

### Implementation for User Story 2

- [X] T019 [P] [US2] Implement RAG pipeline (retrieval from Qdrant, response generation via OpenAI) ensuring constitutional RAG rules (citations, scope refusal) in `/src/backend/rag/chatbot_service.py` (depends on T008, T009).
- [X] T020 [P] [US2] Define Pydantic models for `Chatbot Query` and `Chatbot Response` in `/src/backend/models/chatbot.py`.
- [ ] T021 [US2] Implement service to manage `Chatbot Query` and `Chatbot Response` persistence in `/src/backend/services/chatbot_session_service.py`.
- [X] T022 [US2] Implement endpoint `/chatbot/query` (POST) for chatbot interaction (refer to `contracts/openapi.yaml`) in `/src/backend/api/chatbot_endpoints.py` (depends on T019, T021).
- [X] T023 [US2] Develop basic Docusaurus component for chatbot widget in `/docs/src/components/ChatbotWidget.js`.
- [X] T024 [US2] Integrate ChatbotWidget into Docusaurus layout/pages in `/docs/src/theme/Layout.js` or similar.

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Automated Deployment (P3)

**Goal**: Implement automated CI/CD for building and deploying the Docusaurus textbook to GitHub Pages.

**Independent Test**: Create a small content change, push to a feature branch, merge to main, and observe successful automated deployment to GitHub Pages.

### Implementation for User Story 3

- [X] T025 [P] [US3] Configure GitHub Actions workflow to build Docusaurus site on push to main branch in `/.github/workflows/build_docs.yml`.
- [X] T026 [P] [US3] Configure GitHub Actions workflow to deploy Docusaurus site to GitHub Pages in `/.github/workflows/deploy_docs.yml` (depends on T025).

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T027 Implement comprehensive error handling and logging across the backend (review `/src/backend/core/errors.py`, `/src/backend/core/logging.py`).
- [X] T028 Implement authentication for API endpoints (initial public access will need to be secured) in `/src/backend/core/security.py`, `/src/backend/api/auth_endpoints.py`.
- [X] T029 Conduct performance testing against `SC-002` (chatbot response time) and `SC-003` (CI/CD deployment time).
- [X] T030 Implement validation checks for generated content `FR-002`, `FR-003`, `FR-004`, `FR-009` in `/src/backend/generation/validators.py`.
- [X] T031 Update overall project documentation, including READMEs for backend and frontend.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 (e.g., using generated chunks) but should be independently testable through its API.
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Integrates with Docusaurus setup from US1 but is independently focused on deployment.

### Within Each User Story

- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, User Stories 1, 2, and 3 can start in parallel (if team capacity allows).
- Within User Story 1, T012 and T014 can run in parallel.
- Within User Story 2, T019 and T020 can run in parallel.
- Within User Story 3, T025 and T026 are sequential due to their nature.

---

## Parallel Example: User Story 1 (AI-Assisted Chapter Generation)

```bash
# Launch Models and Services in parallel where possible:
- [ ] T012 [P] [US1] Define Pydantic models for `Textbook Chapter` and `Content Chunk` (corresponding to `data-model.md`) in `/src/backend/models/chapter.py`.
- [ ] T014 [P] [US1] Implement service to manage `Content Chunk` storage and retrieval (Markdown files and metadata) in `/src/backend/services/chunk_service.py`.
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready (Manual deployment will be required if US3 is not implemented)

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (AI-Assisted Chapter Generation)
   - Developer B: User Story 2 (Retrieval-Augmented Chatbot)
   - Developer C: User Story 3 (Automated Deployment)
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing (if TDD was adopted)
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
