---
id: 1
title: Create Project Constitution
stage: constitution
date: 2025-12-15
surface: agent
model: gemini-pro
feature: none
branch: master
user: User
command: /sp.constitution
labels: [constitution, setup]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
- .specify/memory/constitution.md
- .gemini/commands/sp.constitution.toml
- .specify/templates/plan-template.md
tests:
- none
---

## Prompt

/sp.constitution Create a Docusaurus textbook on Physical AI & Humanoid Robotics, deployed to GitHub Pages, with an embedded RAG chatbot using OpenAI, FastAPI, Qdrant, and Neon.
1. Core Rules
Write the book in small markdown chunks.
Each file must have frontmatter:
id, title, chapter, section, summary, keywords, canonical_excerpt, last_modified.
Keep all text concise and non-repetitive.
Chatbot must answer only from book content and cite chapter/section.
No unsafe robotics instructions.
All content must be easy for Spec-Kit to generate and Claude Code to edit.
2. Deliverables
Docusaurus book (markdown/MDX).
Backend: FastAPI + OpenAI + Qdrant + Neon.
Embedded chat widget inside the book.
GitHub Pages deployment + CI.
3. File Layout
/docs/
/spec/
/src/backend/
/scripts/
/.github/workflows/
CONSTITUTION.md
4. Writing Rules
Chunk size ~400–800 tokens.
2–8 short paragraphs per chunk.
1 short EXERCISE at the end.
canonical_excerpt ≤ 50 words.
No duplication across chunks.
5. RAG Chatbot Rules
Answers only from book → cite chapter/section + excerpt.
If outside scope → politely refuse.
Keep answers short (≤120 tokens).
Safe, ethical robotics only.

## Response snapshot

Created the project constitution and updated relevant templates.

## Outcome

- ✅ Impact: Created the project constitution and updated relevant templates.
- 🧪 Tests: none
- 📁 Files: 
  - .specify/memory/constitution.md
  - .gemini/commands/sp.constitution.toml
  - .specify/templates/plan-template.md
- 🔁 Next prompts: none
- 🧠 Reflection: The process of creating the constitution and updating the templates was successful.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
