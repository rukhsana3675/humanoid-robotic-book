# Feature Specification: Textbook Generation

**Feature Branch**: `002-textbook-generation`  
**Created**: 2025-12-15  
**Status**: Draft  
**Input**: User description: "textbook-generation in the light of constitution"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - AI-Assisted Chapter Generation (Priority: P1)

As a content creator, I want to command the system to generate a new chapter on a specific robotics topic. The system must create the content in small, structured markdown files, ensuring every file strictly adheres to the formatting and content rules defined in the project constitution.

**Why this priority**: This is the core value proposition—automating the creation of foundational content. Without this, there is no textbook to build upon.

**Independent Test**: Can be fully tested by requesting a single chapter (e.g., "Robot Kinematics") and verifying that the output is a set of markdown files that pass all constitutional checks (frontmatter, size, structure).

**Acceptance Scenarios**:

1. **Given** a valid topic (e.g., "Inverse Kinematics"), **When** the generation command is run, **Then** a new directory under `/docs` is created containing markdown files.
2. **Given** a set of generated markdown files, **When** they are inspected, **Then** each file MUST contain the required frontmatter (`id`, `title`, `chapter`, `section`, etc.) and an "EXERCISE" section.

---

### User Story 2 - Retrieval-Augmented Chatbot (Priority: P2)

As a reader of the textbook, I want to ask questions in a chat widget and get answers that are sourced directly and exclusively from the textbook's content. Each answer must include a citation pointing to the specific chapter and section, so I can read further.

**Why this priority**: The chatbot provides an interactive learning experience and makes the content more accessible and searchable, which is a key deliverable.

**Independent Test**: Can be tested by loading a pre-generated textbook into the backend, opening the chat widget, and asking a question whose answer is known to be in the text.

**Acceptance Scenarios**:

1. **Given** a question whose answer is in the textbook, **When** the question is submitted, **Then** the chatbot provides a correct answer and a valid citation.
2. **Given** a question whose answer is NOT in the textbook, **When** the question is submitted, **Then** the chatbot politely refuses to answer.

---

### User Story 3 - Automated Deployment (Priority: P3)

As a developer, I want the Docusaurus textbook to be automatically built and deployed to GitHub Pages every time changes are merged into the main branch, ensuring the live version is always up-to-date.

**Why this priority**: Automates the release process, reduces manual effort, and ensures readers always have the latest version of the content.

**Independent Test**: Can be tested by creating a pull request with a small change to a document, merging it, and verifying that the GitHub Pages site is updated within a few minutes.

**Acceptance Scenarios**:

1. **Given** a merged pull request with content changes, **When** the CI/CD pipeline completes, **Then** the live GitHub Pages site reflects the changes.

---

### Edge Cases

- How does the system handle a request for a topic that is too broad or ambiguous?
- What happens if the RAG chatbot finds multiple conflicting answers in the text?
- How are unsafe or unethical robotics instructions identified and prevented during content generation?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST generate textbook content in Markdown format.
- **FR-002**: All generated markdown files MUST include frontmatter with `id`, `title`, `chapter`, `section`, `summary`, `keywords`, `canonical_excerpt`, and `last_modified`.
- **FR-003**: The generated text content MUST be between 400 and 800 tokens per file ("chunk").
- **FR-004**: Each content chunk MUST end with a short "EXERCISE" section.
- **FR-005**: The system MUST provide a RAG chatbot interface embedded within the Docusaurus site.
- **FR-006**: The chatbot MUST only answer questions using the textbook content as its knowledge source.
- **FR-007**: The chatbot MUST cite the chapter and section for every answer.
- **FR-008**: The chatbot MUST politely refuse to answer questions outside the scope of the textbook.
- **FR-009**: The system MUST NOT generate or provide any unsafe robotics instructions.
- **FR-010**: The system MUST be built on Docusaurus for the frontend and FastAPI/Qdrant/Neon for the backend, as per the constitution.
- **FR-011**: The AI will use a hybrid approach, leveraging both its general knowledge and a curated set of provided documents as sources for content generation.
- **FR-012**: The target readers for this textbook are University Students (undergraduate).


### Key Entities *(include if feature involves data)*

- **Textbook Chapter**: A collection of content chunks related to a high-level topic (e.g., "Dynamics").
- **Content Chunk**: A single markdown file representing a specific sub-topic, adhering to the size and structure rules in the constitution.
- **Chatbot Query**: A user's question submitted to the RAG chatbot.
- **Chatbot Response**: The answer generated by the chatbot, including citations.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of generated markdown files pass a validation check for required frontmatter fields and token count.
- **SC-002**: 95% of user queries to the chatbot receive a relevant answer with correct citations in under 3 seconds.
- **SC-003**: The CI/CD pipeline successfully deploys the textbook to GitHub Pages within 5 minutes of a merge to the main branch.
- **SC-004**: The RAG chatbot refusal rate for out-of-scope questions is 99% or higher.