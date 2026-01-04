<!--
Sync Impact Report:
- Version change: N/A → 1.0.0 (Initial version for hackathon-todo project)
- List of modified principles:
  - Principle 1: [PRINCIPLE_1_NAME] → "Virtual Environment Mandatory"
  - Principle 2: [PRINCIPLE_2_NAME] → "JWT Authentication Enforcement"
  - Principle 3: [PRINCIPLE_3_NAME] → "User Isolation Requirement"
  - Principle 4: [PRINCIPLE_4_NAME] → "Spec-Driven Development"
  - Principle 5: [PRINCIPLE_5_NAME] → "Monorepo Structure Compliance"
  - Principle 6: [PRINCIPLE_6_NAME] → "Type Safety Enforcement"
- Added sections: Technology Stack Requirements, Development Workflow Standards
- Removed sections: None
- Templates requiring updates:
  - ✅ .specify/templates/plan-template.md - "Constitution Check" section aligns with new principles
  - ✅ .specify/templates/spec-template.md - No specific constitution references to update
  - ✅ .specify/templates/tasks-template.md - No specific constitution references to update
- Follow-up TODOs:
  - TODO(RATIFICATION_DATE): Original adoption date unknown, using placeholder
-->

# hackathon-todo Constitution

## Core Principles

### Virtual Environment Mandatory
Every Python file execution MUST create/activate venv first to ensure consistent dependencies and avoid conflicts.

### JWT Authentication Enforcement
All API endpoints require valid JWT token in Authorization header. Backend verifies JWT tokens and extracts user identity for every request.

### User Isolation Requirement
Every query must be filtered by user_id. Users can only access/modify their own tasks. Backend enforces ownership on every operation.

### Spec-Driven Development
Always reference @specs/ before implementation. Specs are source of truth. Code changes require spec updates.

### Monorepo Structure Compliance
Do not deviate from hackathon-todo/ organization. Follow the defined directory structure with specs/, frontend/, and backend/ folders.

### Type Safety Enforcement
TypeScript on frontend, type hints on backend. No direct API calls from frontend - use centralized /lib/api.ts client only.

## Technology Stack Requirements

Frontend: Next.js 16.0.10, TypeScript, Tailwind CSS. Backend: FastAPI, SQLModel, Neon PostgreSQL. Authentication: Better Auth with JWT tokens.

## Development Workflow Standards

Always check @specs/features/[feature].md first. Backend implementation follows @backend/CLAUDE.md context. Frontend implementation follows @frontend/CLAUDE.md context. Use virtual environment for all Python execution.

## Governance

This constitution applies to all Phase II development. Updates require: 1) Specification file modification, 2) CLAUDE.md file update, 3) Documentation of breaking changes, 4) Git commit referencing spec change. Constitution supersedes all other practices.

**Version**: 1.0.0 | **Ratified**: 2025-01-01 | **Last Amended**: 2025-12-31
