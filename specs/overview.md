# Project Overview: hackathon-todo

## Purpose
Transform a console-based todo app into a modern, multi-user web application with persistent storage, authentication, and AI-powered natural language task management.

## Phase
Phase III - AI Chatbot Integration

## Technology Stack
- **Frontend**: Next.js 16.0.10 (App Router), TypeScript, Tailwind CSS, OpenAI ChatKit
- **Backend**: FastAPI (Python), SQLModel, OpenAI Agents SDK, MCP SDK
- **Database**: Neon Serverless PostgreSQL
- **Authentication**: Better Auth (JWT tokens)
- **AI/ML**: OpenAI API, MCP (Model Context Protocol) tools
- **Package Manager**: npm (frontend), uv (backend)

## Architecture
- **Monorepo Structure**: Single repository with organized specs, frontend, and backend folders
- **API Architecture**: REST API with JWT authentication enforcement and MCP tools
- **User Isolation**: Each user can only access/modify their own tasks and conversations
- **Security**: Stateless JWT authentication with token verification on every request
- **Stateless Design**: All conversation state persisted in database, no server-side session storage
- **AI Integration**: OpenAI Agents SDK with custom MCP tools for task management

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

## Completed Features
1. Authentication system (Better Auth with JWT)
2. Task CRUD operations with user isolation
3. RESTful API endpoints with JWT verification
4. Frontend-backend JWT token integration
5. Database schema and connection
6. AI Chatbot with natural language processing
7. MCP tools for task management operations
8. Conversation persistence and resumability
9. OpenAI ChatKit integration for conversational UI

## Implementation Priorities
1. AI Chatbot with natural language task management
2. MCP tools integration for secure task operations
3. Conversation persistence in database
4. Stateless server architecture
5. Frontend integration with OpenAI ChatKit
6. Security and user isolation for multi-user environment