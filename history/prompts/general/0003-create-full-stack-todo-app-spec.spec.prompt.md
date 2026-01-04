---
id: 3
title: Create Full Stack Todo App Spec
stage: spec
date: 2025-12-31
surface: agent
model: claude-haiku-4-5-20251001
feature: full-stack-auth
branch: 1-full-stack-auth
user: unknown
command: sp.specify
labels: ["spec", "full-stack", "authentication", "todo-app", "hackathon-todo"]
links:
  spec: specs/features/task-crud.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/overview.md
  - specs/architecture.md
  - specs/features/task-crud.md
  - specs/features/authentication.md
  - specs/api/rest-endpoints.md
  - specs/database/schema.md
  - specs/ui/components.md
  - specs/features/checklists/requirements.md
  - specs/features/checklists/authentication-checklist.md
  - backend/CLAUDE.md
  - frontend/CLAUDE.md
  - .spec-kit/config.yaml
  - README.md
tests:
  - none
---

## Prompt

I am working on a Phase 2 Todo Full-Stack Web Application using a monorepo structure. Please analyze this project and create comprehensive specifications PROJECT CONTEXT: - Phase: II - Full-Stack Web Application (Next.js, FastAPI, SQLModel, Neon DB) - This transforms a console app into a modern multi-user web app with persistent storage - Using Qwen Code (not Claude Code) with Spec-Kit Plus CRITICAL REQUIREMENTS TO INCLUDE IN SPECS: VIRTUAL ENVIRONMENT MANDATORY: - Every Python file execution MUST create/activate venv first - Backend packages installed with: uv add fastapi, uv add pydantic, uv add sqlmodel, uv add psycopg2, uv add uuid, uv add python-dotenv - Frontend created with: npx create-next-app@16.0.10 - Prevent "module not found" errors by ensuring virtual environment is always activated JWT AUTHENTICATION ENFORCEMENT: - Better Auth for authentication with JWT token integration - All API endpoints require valid JWT token in Authorization: Bearer <token> header - Backend must verify JWT tokens and extract user identity for every request - Shared secret BETTER_AUTH_SECRET in both frontend and backend - Token expiry (e.g., 7 days) must be implemented USER ISOLATION REQUIREMENT: - Every database query MUST be filtered by user_id - Users can only access/modify their own tasks - Backend enforces ownership on every CRUD operation - Return 401 Unauthorized for invalid/missing tokens - Each user only sees their own tasks (strict user isolation) API ENDPOINTS (all JWT-protected): - GET /api/{user_id}/tasks → List all tasks for authenticated user - POST /api/{user_id}/tasks → Create new task - GET /api/{user_id}/tasks/{id} → Get task details - PUT /api/{user_id}/tasks/{id} → Update task - DELETE /api/{user_id}/tasks/{id} → Delete task - PATCH /api/{user_id}/tasks/{id}/complete → Toggle completion status SPEC-DRIVEN DEVELOPMENT: - Always reference @specs/ before implementation - Specifications are the source of truth - Code changes require spec updates - Follow Spec-Kit monorepo folder structure: hackathon-todo/ ├── .spec-kit/config.yaml ├── specs/ (organized by type: features/, api/, database/, ui/) ├── frontend/ (Next.js 16.0.10 with App Router) └── backend/ (FastAPI with SQLModel) MONOREPO STRUCTURE COMPLIANCE: - Use defined hackathon-todo/ organization - Frontend: Next.js 16.0.10 (App Router), TypeScript, Tailwind CSS - Backend: FastAPI, SQLModel, Neon PostgreSQL - Database: Neon Serverless PostgreSQL (credentials in backend/.env file) - Do not deviate from the specified directory structure TYPE SAFETY ENFORCEMENT: - TypeScript on frontend with strict typing - Type hints on backend with Pydantic models - No direct API calls from frontend - use centralized /lib/api.ts client only DATABASE INTEGRATION: - Neon DB linked with Vercel - Credentials stored in backend/.env file - SQLModel ORM for all database operations - Schema must include users table (Better Auth) and tasks table SECURITY REQUIREMENTS: - Stateless JWT authentication (no shared DB session) - Token-based user verification - Filter all responses to only include authenticated user's data - Task ownership enforced on every operation SPECIFICATIONS TO CREATE/UPDATE: 1. @specs/overview.md - Project purpose, current phase, tech stack 2. @specs/features/task-crud.md - Task CRUD operations with acceptance criteria 3. @specs/features/authentication.md - Better Auth implementation with JWT 4. @specs/api/rest-endpoints.md - All API endpoints with authentication requirements 5. @specs/database/schema.md - Database schema with users and tasks tables 6. @specs/ui/components.md - Frontend component structure 7. @specs/architecture.md - System architecture with frontend-backend integration DEVELOPMENT WORKFLOW: 1. Read spec: @specs/features/[feature].md 2. Implement backend: Follow @backend/CLAUDE.md guidelines (if not find, make one and add this details in it # Backend Guidelines ## Stack - FastAPI - SQLModel (ORM) - Neon PostgreSQL ## Project Structure - `main.py` - FastAPI app entry point - `models.py` - SQLModel database models - `routes/` - API route handlers - `db.py` - Database connection ## API Conventions - All routes under `/api/` - Return JSON responses - Use Pydantic models for request/response - Handle errors with HTTPException ## Database - Use SQLModel for all database operations - Connection string from environment variable: DATABASE_URL ## Running uvicorn main:app --reload --port 8000 ) 3. Implement frontend: Follow @frontend/CLAUDE.md guidelines (if not find, make one and add this details in it # Frontend Guidelines ## Stack - Next.js 16.0.10 (App Router) - TypeScript - Tailwind CSS ## Patterns - Use server components by default - Client components only when needed (interactivity) - API calls go through `/lib/api.ts` ## Component Structure - `/components` - Reusable UI components - `/app` - Pages and layouts ## API Client All backend calls should use the api client: import { api } from '@/lib/api' const tasks = await api.getTasks() ## Styling - Use Tailwind CSS classes - No inline styles - Follow existing component patterns ) 4. Test and iterate 5. Update specs if requirements change CONSTITUTION ADHERENCE: - All specifications must align with the hackathon-todo Constitution principles - Virtual Environment Mandatory principle for all Python operations - JWT Authentication Enforcement for all API endpoints - User Isolation Requirement for all data access - Spec-Driven Development workflow - Monorepo Structure Compliance - Type Safety Enforcement SPEC-KIT CONFIGURATION: - Phases: Currently in phase2-web (features: [task-crud, authentication]) - Reference specs using @specs/features/task-crud.md format - Organized specs in features/, api/, database/, ui/ directories IMPLEMENTATION PRIORITIES: 1. Authentication system (Better Auth with JWT) 2. Task CRUD operations with user isolation 3. RESTful API endpoints with JWT verification 4. Frontend-backend JWT token integration 5. Database schema and connection IMPORTANT: Since I'm using Qwen Code (not Claude Code), ensure specifications are Qwen-compatible and follow the same Spec-Kit conventions for seamless integration.

## Response snapshot

I have successfully created comprehensive specifications for the hackathon-todo full-stack web application based on your requirements. The following specifications have been created:

1. **Project Overview** (`specs/overview.md`) - Project purpose, current phase, and tech stack
2. **Architecture** (`specs/architecture.md`) - System architecture with frontend-backend integration
3. **Task CRUD Operations** (`specs/features/task-crud.md`) - Task CRUD operations with acceptance criteria
4. **Authentication** (`specs/features/authentication.md`) - Better Auth implementation with JWT
5. **API Endpoints** (`specs/api/rest-endpoints.md`) - All API endpoints with authentication requirements
6. **Database Schema** (`specs/database/schema.md`) - Database schema with users and tasks tables
7. **UI Components** (`specs/ui/components.md`) - Frontend component structure

Additionally, I've created:
- Backend guidelines (`backend/CLAUDE.md`)
- Frontend guidelines (`frontend/CLAUDE.md`)
- Spec quality checklists
- Spec-Kit configuration file
- Updated README with project information

All specifications adhere to the hackathon-todo Constitution principles and include the required elements such as JWT authentication enforcement, user isolation requirements, virtual environment mandates, and type safety enforcement.

## Outcome

- ✅ Impact: Comprehensive specifications created for the hackathon-todo full-stack application
- 🧪 Tests: none
- 📁 Files: Multiple spec files created across features, api, database, and ui directories
- 🔁 Next prompts: Ready for planning with `/sp.plan` command
- 🧠 Reflection: The specifications provide clear guidance for implementing the full-stack todo application with proper security and architecture patterns.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A