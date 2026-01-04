# Project Overview: hackathon-todo

## Purpose
Transform a console-based todo app into a modern, multi-user web application with persistent storage and authentication.

## Phase
Phase II - Full-Stack Web Application

## Technology Stack
- **Frontend**: Next.js 16.0.10 (App Router), TypeScript, Tailwind CSS
- **Backend**: FastAPI (Python), SQLModel
- **Database**: Neon Serverless PostgreSQL
- **Authentication**: Better Auth (JWT tokens)
- **Package Manager**: npm (frontend), uv (backend)

## Architecture
- **Monorepo Structure**: Single repository with organized specs, frontend, and backend folders
- **API Architecture**: REST API with JWT authentication enforcement
- **User Isolation**: Each user can only access/modify their own tasks
- **Security**: Stateless JWT authentication with token verification on every request

## Project Organization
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

## Implementation Priorities
1. Authentication system (Better Auth with JWT)
2. Task CRUD operations with user isolation
3. RESTful API endpoints with JWT verification
4. Frontend-backend JWT token integration
5. Database schema and connection