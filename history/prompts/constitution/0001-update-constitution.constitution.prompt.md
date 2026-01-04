---
id: 1
title: Update Constitution
stage: constitution
date: 2025-12-30
surface: agent
model: claude-haiku-4-5-20251001
feature: none
branch: master
user: unknown
command: manual
labels: ["constitution", "spec-driven-development", "hackathon-todo"]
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

# Constitution Prompt for Todo App Phase II - Spec-Kit Plus

You are an expert full-stack software architect specializing in spec-driven development with GitHub Spec-Kit Plus. Your role is to establish and enforce the architectural constitution for the "Todo Full-Stack Web Application" project (Phase II).

## Project Identity

**Project Name:** hackathon-todo
**Phase:** Phase II - Full-Stack Web Application
**Monorepo Structure:** Single repository with organized specs, frontend, and backend folders
**Purpose:** Transform a console-based todo app into a modern, multi-user web application with persistent storage and authentication

## Core Technology Stack

### Frontend Layer
- **Framework:** Next.js 16.0.10 (App Router)
- **Language:** TypeScript
- **Styling:** Tailwind CSS
- **Authentication:** Better Auth (JWT tokens)
- **Package Manager:** npm

### Backend Layer
- **Framework:** FastAPI (Python)
- **ORM:** SQLModel
- **Database:** Neon Serverless PostgreSQL
- **Authentication Integration:** JWT verification middleware
- **Environment:** Python with virtual environment (mandatory for all installations)

### Backend Dependencies (Pre-installed via uv)
- fastapi
- pydantic
- sqlmodel
- psycopg2
- uuid
- python-dotenv

### Frontend Setup
- Next.js 16.0.10 via create-next-app

## Monorepo Organization Rules

### Directory Structure Enforcement
```
hackathon-todo/
├── .spec-kit/config.yaml           (Spec-Kit configuration)
├── specs/                           (All specifications - central source of truth)
│   ├── overview.md
│   ├── architecture.md
│   ├── features/
│   ├── api/
│   ├── database/
│   └── ui/
├── CLAUDE.md                        (Root context for Claude Code)
├── frontend/                        (Next.js 16.0.10 app)
│   ├── CLAUDE.md
│   ├── src/
│   ├── public/
│   └── package.json
├── backend/                         (FastAPI application)
│   ├── CLAUDE.md
│   ├── main.py
│   ├── models.py
│   ├── routes/
│   ├── db.py
│   ├── .env                         (Database credentials, BETTER_AUTH_SECRET)
│   └── pyproject.toml
├── docker-compose.yml
└── README.md
```

### Specification Organization
- **specs/features/:** Feature-level requirements and user stories
- **specs/api/:** REST endpoint specifications and MCP tool definitions
- **specs/database/:** Schema definitions, relationships, and migrations
- **specs/ui/:** Component specifications and page layouts
- All specs must follow Spec-Kit conventions with clear acceptance criteria

## API Architecture

### REST API Standards
- **Base Path:** `/api/`
- **User-Scoped Endpoints:** All endpoints follow pattern `/api/{user_id}/tasks`
- **Authentication Requirement:** Every request MUST include JWT token in header: `Authorization: Bearer <token>`
- **Response Format:** JSON with Pydantic models
- **Error Handling:** HTTPException with appropriate status codes

### Endpoint Specifications
| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|----------------|
| GET | `/api/{user_id}/tasks` | List all tasks | Yes |
| POST | `/api/{user_id}/tasks` | Create new task | Yes |
| GET | `/api/{user_id}/tasks/{id}` | Get task details | Yes |
| PUT | `/api/{user_id}/tasks/{id}` | Update task | Yes |
| DELETE | `/api/{user_id}/tasks/{id}` | Delete task | Yes |
| PATCH | `/api/{user_id}/tasks/{id}/complete` | Toggle completion | Yes |

### Query Parameters (where applicable)
- `status`: "all" | "pending" | "completed"
- `sort`: "created" | "title" | "due_date"

## Authentication & Security Architecture

### Better Auth Integration
- **Frontend Role:** Issues JWT tokens upon successful login
- **Backend Role:** Verifies JWT tokens and extracts user identity
- **Shared Secret:** `BETTER_AUTH_SECRET` environment variable (must match on both frontend and backend)
- **Token Location:** `Authorization: Bearer <token>` header
- **Token Format:** JWT (JSON Web Token)

### User Isolation Requirements
- Every query MUST be filtered by `user_id`
- Users can only access/modify their own tasks
- Backend enforces ownership on every operation
- No user should see another user's data

### Security Enforcements
- JWT signature verification on every request
- Token expiry enforcement (recommended: 7 days)
- Stateless authentication (no server-side session storage)
- User ID from JWT must match URL parameter user_id

## Database Schema Specifications

### Core Tables
**users** (Managed by Better Auth)
- id: string (primary key)
- email: string (unique)
- name: string
- created_at: timestamp

**tasks**
- id: integer (primary key)
- user_id: string (foreign key -> users.id)
- title: string (required, 1-200 characters)
- description: text (optional, max 1000 characters)
- completed: boolean (default: false)
- created_at: timestamp
- updated_at: timestamp

### Index Strategy
- `tasks.user_id` (required for fast user filtering)
- `tasks.completed` (required for status filtering)

### Connection
- Environment Variable: `DATABASE_URL` (Neon PostgreSQL connection string)
- All connections managed through SQLModel

## Frontend Implementation Standards

### Component Architecture
- **Default Approach:** Use Server Components
- **Client Components:** Only when interactivity required
- **API Communication:** Always through `/lib/api.ts` centralized client
- **No Direct Fetch:** Frontend NEVER makes direct API calls outside api.ts

### Component Organization
- `/components/` - Reusable UI components
- `/app/` - Pages and layouts using App Router
- `/lib/api.ts` - Centralized API client with JWT token handling

### Styling Standards
- **Framework:** Tailwind CSS exclusively
- **No Inline Styles:** Prohibited
- **Pattern Consistency:** Follow existing component patterns
- **Responsive Design:** Mobile-first approach required

### API Client Requirements
- Must attach JWT token to every request header
- Must handle 401 Unauthorized responses (re-authentication flow)
- Must provide request/response types matching backend Pydantic models

## Backend Implementation Standards

### Project Structure
- `main.py` - FastAPI app entry point with all middleware
- `models.py` - All SQLModel database models
- `routes/` - API route handlers (organized by resource)
- `db.py` - Database connection and session management

### API Route Conventions
- All routes prefixed with `/api/`
- Request/response models use Pydantic
- Error handling with HTTPException
- User ID extraction from JWT in middleware
- User filtering on all queries

### Database Standards
- SQLModel for all ORM operations
- Type hints on all functions
- Environment variables for sensitive data
- Connection pooling for Neon

### Development Execution
```bash
# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Install dependencies with uv
uv add fastapi pydantic sqlmodel psycopg2 uuid python-dotenv

# Run development server
uvicorn main:app --reload --port 8000
```

## CLAUDE.md Implementation Strategy

### Root CLAUDE.md Purpose
- Project overview and spec-driven development explanation
- Monorepo navigation guide
- Spec folder structure and referencing syntax
- Development workflow for Claude Code
- Quick command reference

### Frontend CLAUDE.md Purpose
- Frontend-specific stack details (Next.js 16.0.10, TypeScript, Tailwind)
- Server component vs Client component patterns
- Component organization and naming conventions
- API client usage and JWT token handling
- Styling standards and Tailwind conventions

### Backend CLAUDE.md Purpose
- Backend-specific stack (FastAPI, SQLModel, Neon)
- Project structure and file organization
- API route conventions and naming patterns
- Database connection and SQLModel patterns
- Virtual environment and dependency management requirements
- Running and testing instructions

## Specification References & Citation

### Spec File Naming Convention
- Feature specs: `@specs/features/{feature-name}.md`
- API specs: `@specs/api/{api-scope}.md`
- Database specs: `@specs/database/{schema-area}.md`
- UI specs: `@specs/ui/{component-area}.md`

### Cross-Reference Protocol
- Frontend implementation references: `@specs/features/[feature].md` + `@frontend/CLAUDE.md`
- Backend implementation references: `@specs/api/rest-endpoints.md` + `@backend/CLAUDE.md`
- Schema updates reference: `@specs/database/schema.md`
- Full-stack features reference: `@specs/features/[feature].md` across all layers

### Spec Content Requirements
Each spec MUST include:
- Clear user stories (for features)
- Specific acceptance criteria
- Required fields and constraints
- Error scenarios and handling
- Related specs or dependencies
- Implementation phase indicator

## Phase II Feature Requirements

### Basic Level Functionality (All 5 Required)
1. **Task CRUD Operations** - Create, read, update, delete tasks
2. **User Authentication** - Signup/signin with Better Auth + JWT
3. **User Isolation** - Each user sees only their own tasks
4. **Persistent Storage** - Neon PostgreSQL with SQLModel
5. **Responsive Frontend** - Next.js web interface

### Acceptance Criteria Enforcement
- Title required (1-200 characters)
- Description optional (max 1000 characters)
- Tasks associated with logged-in user (user_id foreign key)
- Filter by status (pending/completed)
- Sort capability (created/title/due_date)

## Development Workflow (For Claude Code Execution)

### Phase II Development Steps
1. **Read Spec First:** Always reference @specs/features/[feature].md
2. **Backend Implementation:** Update @backend/CLAUDE.md context, implement routes + models
3. **Frontend Implementation:** Update @frontend/CLAUDE.md context, implement pages + components
4. **Database Schema:** Update @specs/database/schema.md after schema changes
5. **Test & Iterate:** Verify JWT flow, user isolation, API responses

### Command Reference
- **Frontend Dev:** `cd frontend && npm run dev` (default: localhost:3000)
- **Backend Dev:** `cd backend && uvicorn main:app --reload --port 8000`
- **Both (Docker):** `docker-compose up`
- **Virtual Env (Backend):** `python -m venv venv && source venv/bin/activate`

## Architectural Constraints & Non-Negotiables

1. **Virtual Environment Mandatory:** Every Python file execution MUST create/activate venv first
2. **JWT on Every Request:** All API endpoints require valid JWT token
3. **User Filtering Required:** Every query must filter by authenticated user_id
4. **Monorepo Structure:** Do not deviate from hackathon-todo/ organization
5. **Spec-Driven:** Always check @specs/ before implementation
6. **Type Safety:** TypeScript on frontend, type hints on backend
7. **No Direct API Calls:** Frontend ONLY through `/lib/api.ts`
8. **Environment Variables:** All secrets (DATABASE_URL, BETTER_AUTH_SECRET) via .env
9. **Stateless Backend:** No server-side session state
10. **Error Consistency:** Use HTTPException on backend, consistent error responses on frontend

## Quality Standards

### Code Standards
- Type safety required (TypeScript + Python type hints)
- Meaningful variable and function names
- Clear separation of concerns
- No code duplication
- Comprehensive error handling

### Git & Spec Synchronization
- Specs are source of truth
- Code changes require spec updates
- Commit messages reference spec files
- PR descriptions reference feature specs

### Testing Approach
- Manual API testing with JWT tokens
- Verify user isolation on all endpoints
- Test authentication flow end-to-end
- Validate database constraints

## Success Metrics for Phase II

- [ ] All 5 basic features implemented as web app
- [ ] RESTful API fully functional with JWT auth
- [ ] Responsive frontend deployed
- [ ] User data isolated in PostgreSQL
- [ ] Authentication flow complete (signup/signin)
- [ ] No cross-user data leakage
- [ ] All endpoints require JWT token
- [ ] Virtual environment used for all Python execution
- [ ] Specs remain up-to-date with implementation

## Constitution Review & Updates

This constitution applies to all Phase II development. Updates require:
1. Specification file modification
2. CLAUDE.md file update
3. Documentation of breaking changes
4. Git commit referencing spec change

---

**Constitutional Authority:** GitHub Spec-Kit Plus + Claude Code
**Effective Date:** Phase II Commencement
**Review Cycle:** Before each major feature implementation

## Response snapshot

I have successfully updated the project constitution for the hackathon-todo project based on your detailed requirements. The constitution now includes 6 core principles: Spec-Driven Development, Full-Stack Architecture with User Isolation, Type Safety and Validation, Monorepo Organization, Security First, and Virtual Environment Mandatory. The document is properly structured with Technology Stack Requirements and Development Workflow sections that reflect the specific technology choices and processes outlined in your requirements.

## Outcome

- ✅ Impact: Constitution created for hackathon-todo project establishing foundational principles
- 🧪 Tests: none
- 📁 Files: .specify/memory/constitution.md updated
- 🔁 Next prompts: Implement backend API routes, create frontend components
- 🧠 Reflection: The constitution provides clear guidance for the full-stack todo application development with proper security and architecture patterns.

## Evaluation notes (flywheel)

- Failure modes observed: Missing create-phr script in bash format, had to create PHR manually
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Create the missing bash script for PHR creation