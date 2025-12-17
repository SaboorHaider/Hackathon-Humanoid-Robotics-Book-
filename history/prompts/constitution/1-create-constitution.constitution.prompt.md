---
id: 1
title: Create Constitution
stage: constitution
date: 2025-12-16
surface: agent
model: Claude Sonnet 4.5
feature: none
branch: main
user: user
command: /sp.constitution
labels: ["constitution","setup","project"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

```
Prompt

Project: AI-Spec Driven Book + RAG Chatbot

Vision:
Spec-driven, production-ready book with built-in AI help.
Core Principles:


Accuracy via specs


Clarity for dev audience


Hands-on, reproducible


AI-first workflow


Standards:


Tooling: Spec-Kit Plus + Claude Code


Docs: Docusaurus


Deploy: GitHub Pages


Code-first writing


Clean, modular specs


RAG Chatbot Rules:


Stack: OpenAI Agents/ChatKit, FastAPI


DB: Neon Postgres (serverless)


Vector: Qdrant Cloud (free)


Answers only from book content


Support user-selected text Q&A


Constraints:


Public GitHub repo


Free-tier services only


Secure env vars


Clear setup docs


Success Criteria:


Book live on GitHub Pages


RAG chatbot embedded & working


Accurate answers from content only


Specs fully implemented


/sp.constitution Prompt
Project: AI-Spec Driven Book + RAG Chatbot
Vision:
Spec-driven, production-ready book with built-in AI help.
Core Principles:


Accuracy via specs


Clarity for dev audience


Hands-on, reproducible


AI-first workflow


Standards:


Tooling: Spec-Kit Plus + Claude Code


Docs: Docusaurus


Deploy: GitHub Pages


Code-first writing


Clean, modular specs


RAG Chatbot Rules:


Stack: OpenAI Agents/ChatKit, FastAPI


DB: Neon Postgres (serverless)


Vector: Qdrant Cloud (free)


Answers only from book content


Support user-selected text Q&A


Constraints:


Public GitHub repo


Free-tier services only


Secure env vars


Clear setup docs


Success Criteria:


Book live on GitHub Pages


RAG chatbot embedded & working


Accurate answers from content only


Specs fully implemented
```

## Response snapshot

Created a project constitution file based on the provided specifications for the AI-Spec Driven Book + RAG Chatbot project. The constitution includes six core principles, technology stack standards, development workflow guidelines, and governance rules.

## Outcome

- ✅ Impact: Created initial project constitution at .specify/memory/constitution.md with all required principles and constraints
- 🧪 Tests: none
- 📁 Files: Updated .specify/memory/constitution.md with project-specific constitution
- 🔁 Next prompts: Proceed with creating spec, plan, and tasks for the project
- 🧠 Reflection: Constitution captures all specified principles and constraints effectively

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin creating project specification