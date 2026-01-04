# Backend Context for hackathon-todo

## Overview
This is the backend component of the hackathon-todo application, built with FastAPI and Python. It provides REST API endpoints for task management with JWT authentication and user isolation.

## Technology Stack
- **Framework**: FastAPI (Python)
- **ORM**: SQLModel
- **Database**: Neon Serverless PostgreSQL
- **Authentication**: Better Auth with JWT tokens
- **Package Manager**: uv

## Architecture
- REST API with JWT-protected endpoints
- User isolation through user_id filtering
- SQLModel for database models and queries
- Pydantic for request/response validation

## Key Endpoints
- `GET /api/{user_id}/tasks` - List all tasks for user
- `POST /api/{user_id}/tasks` - Create new task
- `GET /api/{user_id}/tasks/{id}` - Get task details
- `PUT /api/{user_id}/tasks/{id}` - Update task
- `DELETE /api/{user_id}/tasks/{id}` - Delete task
- `PATCH /api/{user_id}/tasks/{id}/complete` - Toggle completion

## Security
- All endpoints require JWT token in Authorization header
- User ID from JWT must match URL parameter user_id
- All database queries filtered by user_id for data isolation
- Input validation on all endpoints

## Development Workflow
- Always use virtual environment (uv venv)
- Follow type hints in all function signatures
- Reference specifications in `specs/` before implementation
- Ensure all database queries filter by user_id
- Test authentication and authorization on all endpoints