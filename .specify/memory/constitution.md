<!--
Sync Impact Report:
- Version change: 1.0.0 → 2.0.0 (Major update for Phase III - AI Chatbot with MCP tools)
- List of modified principles:
  - Principle 1: "Virtual Environment Mandatory" → "Virtual Environment Mandatory"
  - Principle 2: "JWT Authentication Enforcement" → "JWT Authentication & User Isolation"
  - Principle 3: "User Isolation Requirement" → "Stateless Architecture Enforcement" 
  - Principle 4: "Spec-Driven Development" → "Spec-Driven Development Mandatory"
  - Principle 5: "Monorepo Structure Compliance" → "Monorepo Structure Compliance"
  - Principle 6: "Type Safety Enforcement" → "Type Safety Enforcement"
  - Principle 7: "No Manual Coding Allowed" (NEW)
  - Principle 8: "MCP Tools Compliance" (NEW)
  - Principle 9: "Conversation Persistence" (NEW)
  - Principle 10: "OpenAI Agents SDK Usage" (NEW)
  - Principle 11: "Frontend Technology" (NEW)
  - Principle 12: "Database Extensions" (NEW)
  - Principle 13: "Agent Behavior Strict Adherence" (NEW)
- Added sections: MCP Tools Requirements, AI Agent Behavior Standards, Conversation Management
- Removed sections: None
- Templates requiring updates:
  - ✅ .specify/templates/plan-template.md - Updated to align with new principles
  - ✅ .specify/templates/spec-template.md - Updated to include MCP tools and AI agent specs
  - ✅ .specify/templates/tasks-template.md - Updated to reflect AI agent development tasks
- Follow-up TODOs:
  - TODO(RATIFICATION_DATE): Original adoption date unknown, using placeholder
-->

# hackathon-todo Constitution - Phase III

## Core Principles

### Virtual Environment Mandatory
Every Python file execution MUST create/activate venv first to ensure consistent dependencies and avoid conflicts.

### JWT Authentication & User Isolation
All API endpoints require valid JWT token in Authorization header. Backend verifies JWT tokens, extracts user identity, ensures path user_id matches authenticated user_id, and filters all database operations by user_id. Users can only access/modify their own tasks and conversations.

### Stateless Architecture Enforcement
The FastAPI server and MCP tools MUST be completely stateless. All conversation state (history, messages) and task state MUST be persisted only in the Neon PostgreSQL database. No in-memory sessions, caches, or global variables for user state are allowed.

### Spec-Driven Development Mandatory
All implementation MUST strictly follow the specifications in /specs/. Always reference relevant specs (@specs/features/chatbot.md, @specs/api/mcp-tools.md, @specs/database/schema.md, etc.) before any code changes. Specs are the single source of truth.

### No Manual Coding Allowed
The entire development process MUST follow the Agentic Dev Stack workflow: Write/Update Spec → Generate Plan → Break into Tasks → Implement exclusively via AI (Claude Code / Qwen Code). Manual code edits are strictly prohibited.

### MCP Tools Compliance
The MCP server MUST be built using the Official MCP SDK and expose exactly the specified tools: add_task, list_tasks, complete_task, delete_task, update_task. Each tool MUST accept user_id as a required parameter, enforce user isolation, interact with the database via SQLModel, and return results in the exact format specified.

### Conversation Persistence
Implement Conversation and Message models as specified. The chat endpoint MUST load full history from DB, store user messages and assistant responses immediately, and support resuming conversations across server restarts.

### OpenAI Agents SDK Usage
AI logic MUST use OpenAI Agents SDK with agent + runner pattern. The agent MUST intelligently invoke MCP tools based on natural language input, chain tools when needed (e.g., list then delete), always confirm actions, and handle errors gracefully.

### Frontend Technology
Use OpenAI ChatKit for the conversational UI. Configure with NEXT_PUBLIC_OPENAI_DOMAIN_KEY for production deployment after adding domain to OpenAI allowlist.

### Database Extensions
Extend the existing schema with Conversation and Message models. All operations MUST use SQLModel and respect user_id ownership.

### Monorepo Structure Compliance
Do not deviate from hackathon-todo/ organization. Follow the defined directory structure with specs/, frontend/, backend/, and maintain the exact monorepo layout with /frontend (Next.js + ChatKit), /backend (FastAPI + Agents SDK + MCP), /specs/ (updated with chatbot, mcp-tools, etc.).

### Type Safety Enforcement
TypeScript on frontend, type hints on backend. No direct API calls from frontend - use centralized /lib/api.ts client only.

### Agent Behavior Strict Adherence
The AI agent MUST follow the exact behavior specification: correct tool selection for intents, friendly confirmations, graceful error handling, and support for all listed natural language commands.

## MCP Tools Requirements

The MCP server must implement the following tools with strict adherence to the specifications:
- add_task(user_id, title, description, due_date): Creates a new task for the specified user
- list_tasks(user_id): Returns all tasks for the specified user
- complete_task(user_id, task_id): Marks a task as completed for the specified user
- delete_task(user_id, task_id): Removes a task for the specified user
- update_task(user_id, task_id, updates): Modifies task properties for the specified user

All tools must enforce user isolation, validate user_id matches authenticated user, and return data in the exact format specified in the API contracts.

## AI Agent Behavior Standards

The AI agent must:
- Interpret natural language requests and map them to appropriate MCP tools
- Chain multiple tools when needed (e.g., list tasks before deleting a specific one)
- Provide friendly confirmations before executing destructive operations
- Handle errors gracefully and provide helpful feedback to users
- Maintain conversation context and history appropriately
- Respect user boundaries and only operate on the authenticated user's data

## Conversation Management

- Conversation and Message models must be properly defined with user_id foreign keys
- All conversation history must be persisted to the database
- Conversations must be resumed correctly after server restarts
- Message ordering and threading must be maintained properly
- Conversation metadata (title, creation date, etc.) should be tracked

## Technology Stack Requirements

Frontend: Next.js 16.0.10, TypeScript, Tailwind CSS, OpenAI ChatKit. Backend: FastAPI, SQLModel, Neon PostgreSQL, OpenAI Agents SDK, MCP SDK. Authentication: Better Auth with JWT tokens.

## Development Workflow Standards

Always check @specs/features/[feature].md first. Backend implementation follows @backend/CLAUDE.md context. Frontend implementation follows @frontend/CLAUDE.md context. Use virtual environment for all Python execution. All development follows the Agentic Dev Stack: Spec → Plan → Tasks → AI Implementation.

## Governance

This constitution applies to all Phase III development. Updates require: 1) Specification file modification, 2) CLAUDE.md file update, 3) Documentation of breaking changes, 4) Git commit referencing spec change. Constitution supersedes all other practices. All code changes must be implemented through AI agents following the agentic workflow - no manual coding is permitted.

**Version**: 2.0.0 | **Ratified**: 2025-01-01 | **Last Amended**: 2026-01-04