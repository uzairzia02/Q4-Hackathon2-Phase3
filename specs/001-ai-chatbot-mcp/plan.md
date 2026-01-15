# Implementation Plan: AI Chatbot with MCP Tools Integration

**Branch**: `001-ai-chatbot-mcp` | **Date**: 2026-01-04 | **Spec**: @specs/001-ai-chatbot-mcp/spec.md
**Input**: Feature specification from `/specs/001-ai-chatbot-mcp/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implement an AI chatbot that allows users to manage their todo lists using natural language commands. The system will leverage OpenAI's Agents SDK to interpret user requests and execute MCP tools for task management operations. The architecture is stateless with all conversation data persisted in the database, ensuring conversations can be resumed after server restarts. The system will enforce strict user isolation and implement rate limiting to prevent abuse.

## Technical Context

**Language/Version**: Python 3.11 (backend), TypeScript (frontend)
**Primary Dependencies**: FastAPI, SQLModel, OpenAI Agents SDK, MCP SDK, Neon PostgreSQL, Better Auth, Next.js 16.0.10, OpenAI ChatKit
**Storage**: Neon Serverless PostgreSQL database with SQLModel ORM
**Testing**: pytest for backend, Jest/React Testing Library for frontend
**Target Platform**: Web application (Next.js frontend + FastAPI backend)
**Project Type**: Web application (frontend + backend)
**Performance Goals**: 90% of requests under 5 seconds, 95% task operation accuracy, 98% conversation context maintenance
**Constraints**: Stateless server architecture, user isolation enforcement, rate limiting (100 requests/hour/user), token limit management (50 most recent messages)
**Scale/Scope**: Multi-user system with secure data isolation, conversation persistence, tool chaining capabilities

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Core Principles Compliance

**Virtual Environment Mandatory**: ✅ Python backend will use virtual environment for consistent dependencies

**JWT Authentication & User Isolation**: ✅ All API endpoints will require JWT tokens and verify user_id matches authenticated user

**Stateless Architecture Enforcement**: ✅ FastAPI server will be stateless with all conversation state persisted in Neon PostgreSQL database

**Spec-Driven Development Mandatory**: ✅ All implementation will follow specifications in /specs/ as the single source of truth

**No Manual Coding Allowed**: ✅ Development will follow Agentic Dev Stack workflow: Spec → Plan → Tasks → AI Implementation

**MCP Tools Compliance**: ✅ MCP server will use Official MCP SDK with specified tools: add_task, list_tasks, complete_task, delete_task, update_task

**Conversation Persistence**: ✅ Conversation and Message models will be implemented with chat endpoint loading full history from DB

**OpenAI Agents SDK Usage**: ✅ AI logic will use OpenAI Agents SDK with agent + runner pattern for intelligent tool invocation

**Frontend Technology**: ✅ OpenAI ChatKit will be used for conversational UI with NEXT_PUBLIC_OPENAI_DOMAIN_KEY configuration

**Database Extensions**: ✅ Existing schema will be extended with Conversation and Message models using SQLModel

**Monorepo Structure Compliance**: ✅ Will maintain exact monorepo layout with /frontend (Next.js + ChatKit), /backend (FastAPI + Agents SDK + MCP)

**Type Safety Enforcement**: ✅ TypeScript on frontend, type hints on backend with centralized API client

**Agent Behavior Strict Adherence**: ✅ AI agent will follow exact behavior specification for tool selection, confirmations, and error handling

### MCP Tools Requirements

All MCP tools will be implemented with strict adherence:
- add_task(user_id, title, description): Creates new task for specified user
- list_tasks(user_id): Returns all tasks for specified user
- complete_task(user_id, task_id): Marks task as completed for specified user
- delete_task(user_id, task_id): Removes task for specified user
- update_task(user_id, task_id, updates): Modifies task properties for specified user

All tools will enforce user isolation, validate user_id matches authenticated user, and return data in exact format specified.

### AI Agent Behavior Standards

The AI agent will:
- Interpret natural language requests and map to appropriate MCP tools
- Chain multiple tools when needed (e.g., list tasks before deleting specific one)
- Provide friendly confirmations before executing destructive operations
- Handle errors gracefully and provide helpful feedback to users
- Maintain conversation context and history appropriately
- Respect user boundaries and only operate on authenticated user's data

## Project Structure

### Documentation (this feature)

```text
specs/001-ai-chatbot-mcp/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
backend/
├── main.py              # FastAPI application entry point
├── models.py            # SQLModel database models (Task, Conversation, Message)
├── routes/
│   ├── chat.py          # Chat endpoint implementation
│   ├── tasks.py         # Task management endpoints
│   └── auth.py          # Authentication endpoints
├── services/
│   ├── chat_service.py  # Chat business logic
│   ├── task_service.py  # Task business logic
│   ├── conversation_service.py # Conversation management
│   └── mcp_tools.py     # MCP tools implementation
├── agents/
│   ├── chat_agent.py    # OpenAI agent implementation
│   └── agent_runner.py  # Agent execution logic
├── db.py                # Database connection and session management
├── auth.py              # JWT authentication utilities
├── config.py            # Configuration settings
├── requirements.txt     # Python dependencies
└── tests/               # Backend tests
    ├── test_chat.py
    ├── test_tasks.py
    └── test_auth.py

frontend/
├── src/
│   ├── app/
│   │   ├── api/         # API client and utilities
│   │   ├── chat/        # Chat interface components
│   │   ├── components/  # Reusable UI components
│   │   └── pages/       # Next.js pages
│   ├── lib/             # Shared utilities
│   └── types/           # TypeScript type definitions
├── package.json         # Frontend dependencies
├── next.config.js       # Next.js configuration
└── tsconfig.json        # TypeScript configuration

specs/                   # All specifications
├── 001-ai-chatbot-mcp/  # Current feature specs
├── api/                 # API specifications
├── database/            # Database schema specifications
├── features/            # Feature specifications
├── ui/                  # UI specifications
└── architecture/        # Architecture specifications
```

**Structure Decision**: Web application with separate frontend (Next.js) and backend (FastAPI) following the existing monorepo structure. The backend will handle the MCP tools, OpenAI agent integration, and conversation persistence, while the frontend will provide the chat interface using OpenAI ChatKit.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [None] | [No violations detected] | [All constitution principles satisfied] |
