<!-- SYNC IMPACT REPORT:
Version change: N/A -> 1.0.0
Modified principles: None (new constitution)
Added sections: All sections added
Removed sections: None
Templates requiring updates:
  - .specify/templates/plan-template.md ✅ updated
  - .specify/templates/spec-template.md ✅ updated
  - .specify/templates/tasks-template.md ✅ updated
  - .specify/templates/commands/*.md ⚠ pending
  - README.md ⚠ pending
Follow-up TODOs: None
-->

# AI-Spec Driven Book + RAG Chatbot Constitution

## Core Principles

### I. Accuracy via Specs
Every feature and component must be defined through clear, testable specifications before implementation. All functionality must adhere to documented specs, with deviations requiring spec updates first. This ensures predictability and reduces miscommunication between team members.

### II. Clarity for Dev Audience
All documentation, code, and interfaces must prioritize developer understanding. Clear examples, comprehensive error messages, and intuitive APIs are mandatory. Technical debt related to unclear communication should be addressed immediately.

### III. Hands-on, Reproducible
All processes, deployments, and examples must be reproducible by others. Every tutorial, setup guide, and deployment instruction must be verified by someone other than the author. Nothing should rely on undocumented environmental factors.

### IV. AI-First Workflow
AI assistance and automation should be integrated into every aspect of the development process. From code generation to testing to documentation, leverage AI tools to enhance productivity while maintaining human oversight.

### V. Production-Ready from Day One
Every component must be built with production considerations: error handling, monitoring, security, and performance. Features are not complete until they meet production standards including documentation, tests, and observability.

### VI. Open Source Best Practices
Following public GitHub repository standards with proper licensing, contribution guidelines, security policies, and community engagement. All code must be suitable for public consumption from the start.

## Technology Stack Standards

### Tooling Requirements
- Primary tooling: Spec-Kit Plus + Claude Code for development workflow
- Documentation platform: Docusaurus for static site generation
- Deployment: GitHub Pages for hosting
- Writing approach: Code-first methodology with clean, modular specs

### RAG Chatbot Technical Constraints
- Backend stack: OpenAI Agents/ChatKit with FastAPI
- Database: Neon Postgres (serverless) for data persistence
- Vector storage: Qdrant Cloud (free tier) for embeddings
- Content restriction: Answers only derived from book content
- Feature requirement: Support user-selected text Q&A functionality

## Development Workflow

### Implementation Process
- Spec-driven development: All features must have complete specs before coding begins
- Small, testable diffs: Prefer incremental changes over large commits
- Code references: Cite existing code when modifying/inspecting
- Acceptance criteria: Include clear, testable requirements for each feature

### Quality Standards
- Free-tier service compliance: All infrastructure must work within free tier limitations
- Security practices: Secure environment variables and follow security best practices
- Setup documentation: Provide clear, complete setup instructions
- Public repository readiness: All code must be suitable for public release

## Governance

This constitution serves as the governing document for all project decisions and development practices. All team members must follow these principles, with any deviations requiring formal amendment to this constitution. Code reviews must verify compliance with these standards, and all pull requests should be evaluated against these principles.

**Version**: 1.0.0 | **Ratified**: 2025-12-16 | **Last Amended**: 2025-12-16
