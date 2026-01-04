# hackathon-todo Project Context

## Project Overview
This is the hackathon-todo project - a full-stack web application that transforms a console-based todo app into a modern, multi-user web application with persistent storage and authentication.

## Project Structure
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

## Technology Stack
- **Frontend**: Next.js 16.0.10 (App Router), TypeScript, Tailwind CSS
- **Backend**: FastAPI (Python), SQLModel ORM
- **Database**: Neon Serverless PostgreSQL
- **Authentication**: Better Auth with JWT tokens
- **Package Managers**: npm (frontend), uv (backend)
- **Containerization**: Docker with docker-compose.yml

## Development Workflow
- Always reference specifications in `specs/` before implementation
- Use virtual environment for all Python execution
- Type safety enforced (TypeScript on frontend, type hints on backend)
- No direct API calls from frontend - use centralized `/lib/api.ts` client only
- Every database query must be filtered by user_id for data isolation

## Key Principles
- Virtual Environment Mandatory for all Python execution
- JWT Authentication Enforcement on all endpoints
- User Isolation Requirement with user_id filtering
- Spec-Driven Development with reference to @specs/ files
- Monorepo Structure Compliance with exact directory structure
- Type Safety Enforcement with TypeScript strict and Python type hints