# Architecture Specification: hackathon-todo

## System Overview
The hackathon-todo application is a full-stack web application that transforms a console-based todo app into a modern, multi-user web application with persistent storage and authentication.

## Architecture Layers

### Frontend Layer
- **Framework**: Next.js 16.0.10 (App Router)
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **Authentication**: Better Auth (JWT tokens)
- **Package Manager**: npm

### Backend Layer
- **Framework**: FastAPI (Python)
- **ORM**: SQLModel
- **Database**: Neon Serverless PostgreSQL
- **Authentication Integration**: JWT verification middleware
- **Environment**: Python with virtual environment (mandatory for all installations)

### Database Layer
- **Database**: Neon Serverless PostgreSQL
- **ORM**: SQLModel
- **Schema**: Users table (managed by Better Auth) and Tasks table with user_id foreign key

## Integration Architecture

### Frontend-Backend Communication
- All API calls go through centralized `/lib/api.ts` client
- JWT tokens attached to every request header
- Frontend NEVER makes direct API calls outside api.ts

### Authentication Flow
- Frontend issues JWT tokens upon successful login via Better Auth
- Backend verifies JWT tokens and extracts user identity for every request
- Shared secret `BETTER_AUTH_SECRET` environment variable (must match on both frontend and backend)
- Token expiry enforcement (recommended: 7 days)
- Stateless authentication (no server-side session storage)

### Data Isolation
- Every query MUST be filtered by user_id
- Users can only access/modify their own tasks
- Backend enforces ownership on every operation
- No user should see another user's data

## API Architecture
- **Base Path**: `/api/`
- **User-Scoped Endpoints**: All endpoints follow pattern `/api/{user_id}/tasks`
- **Authentication Requirement**: Every request MUST include JWT token in header: `Authorization: Bearer <token>`
- **Response Format**: JSON with Pydantic models
- **Error Handling**: HTTPException with appropriate status codes

## Security Architecture
- JWT signature verification on every request
- Token expiry enforcement (recommended: 7 days)
- Stateless authentication (no server-side session storage)
- User ID from JWT must match URL parameter user_id
- Environment variables for all secrets (DATABASE_URL, BETTER_AUTH_SECRET)

## Development Architecture
- Virtual environment mandatory for all Python execution
- Type safety enforced (TypeScript on frontend, type hints on backend)
- Spec-driven development workflow
- Monorepo structure compliance
- No code duplication
- Comprehensive error handling