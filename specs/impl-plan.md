# Implementation Plan: hackathon-todo

## Executive Summary

This document outlines the complete implementation plan for the hackathon-todo application, transforming a console-based todo app into a modern, multi-user web application with persistent storage and authentication. The implementation follows a spec-driven approach with a monorepo structure using Spec-Kit conventions.

## Technical Context

### Project Overview
- **Name**: hackathon-todo
- **Phase**: Phase II - Full-Stack Web Application
- **Architecture**: Monorepo with frontend, backend, and specifications
- **Development Approach**: Spec-Driven Development (SDD)

### Technology Stack
- **Frontend**: Next.js 16.0.10 (App Router), TypeScript, Tailwind CSS
- **Backend**: FastAPI (Python), SQLModel ORM
- **Database**: Neon Serverless PostgreSQL
- **Authentication**: Better Auth with JWT tokens
- **Package Managers**: npm (frontend), uv (backend)
- **Containerization**: Docker with docker-compose.yml

### Monorepo Structure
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

## Constitution Check

### Core Principles Verification
- ✅ **Virtual Environment Mandatory**: All Python execution requires venv activation
- ✅ **JWT Authentication Enforcement**: All API endpoints require valid JWT tokens
- ✅ **User Isolation Requirement**: Every query filtered by user_id
- ✅ **Spec-Driven Development**: Always reference @specs/ before implementation
- ✅ **Monorepo Structure Compliance**: Follow exact directory structure
- ✅ **Type Safety Enforcement**: TypeScript strict + Python type hints

### Technology Stack Requirements
- ✅ Frontend: Next.js 16.0.10, TypeScript, Tailwind CSS
- ✅ Backend: FastAPI, SQLModel, Neon PostgreSQL
- ✅ Authentication: Better Auth with JWT tokens

### Development Workflow Standards
- ✅ Always check @specs/features/[feature].md first
- ✅ Backend implementation follows @backend/CLAUDE.md context
- ✅ Frontend implementation follows @frontend/CLAUDE.md context
- ✅ Use virtual environment for all Python execution

## Implementation Phases

### Phase 0: Project Setup and Environment Configuration

#### 0.1 Repository Initialization
- [ ] Create the monorepo structure following the defined organization
- [ ] Initialize git repository with appropriate .gitignore
- [ ] Set up initial CLAUDE.md files for root, frontend, and backend
- [ ] Configure .spec-kit/config.yaml

#### 0.2 Backend Environment Setup
- [ ] Create backend directory
- [ ] Set up Python virtual environment using `uv venv venv`
- [ ] Install required packages: fastapi, pydantic, sqlmodel, psycopg2, uuid, python-dotenv
- [ ] Create initial backend CLAUDE.md context file
- [ ] Set up pyproject.toml with dependencies

#### 0.3 Frontend Environment Setup
- [ ] Create frontend directory using `npx create-next-app@16.0.10`
- [ ] Install additional dependencies: typescript, tailwindcss
- [ ] Configure TypeScript and Tailwind CSS
- [ ] Create initial frontend CLAUDE.md context file

#### 0.4 Database Setup
- [ ] Create Neon Serverless PostgreSQL database
- [ ] Configure DATABASE_URL in backend/.env
- [ ] Set up BETTER_AUTH_SECRET in backend/.env
- [ ] Configure environment variables for both frontend and backend

### Phase 1: Core Backend Implementation

#### 1.1 Database Models
- [ ] Implement User model (managed by Better Auth)
- [ ] Implement Task model with user_id foreign key
- [ ] Add proper validation rules and constraints
- [ ] Create database migration scripts

#### 1.2 Authentication System
- [ ] Integrate Better Auth with JWT configuration
- [ ] Set up JWT token verification middleware
- [ ] Implement user ID extraction from JWT
- [ ] Configure 7-day token expiry

#### 1.3 API Endpoints Implementation
- [ ] Create GET /api/{user_id}/tasks endpoint with filtering and sorting
- [ ] Create POST /api/{user_id}/tasks endpoint with validation
- [ ] Create GET /api/{user_id}/tasks/{id} endpoint
- [ ] Create PUT /api/{user_id}/tasks/{id} endpoint with validation
- [ ] Create DELETE /api/{user_id}/tasks/{id} endpoint
- [ ] Create PATCH /api/{user_id}/tasks/{id}/complete endpoint
- [ ] Implement user_id validation to match JWT user_id

#### 1.4 Security Implementation
- [ ] Implement user isolation on all database queries (filter by user_id)
- [ ] Add JWT token verification on all endpoints
- [ ] Implement proper error responses (401, 403, 404, 422)
- [ ] Add input validation for all endpoints

### Phase 2: Frontend Implementation

#### 2.1 UI Components Development
- [ ] Create layout components (Header, Sidebar, Footer)
- [ ] Develop authentication components (AuthForm, UserMenu)
- [ ] Build task management components (TaskList, TaskItem, TaskForm)
- [ ] Implement filtering and sorting components (TaskFilter, TaskSorter)
- [ ] Create reusable UI elements (Button, Input, Modal, Alert, Spinner)

#### 2.2 API Integration
- [ ] Create centralized API client in /lib/api.ts
- [ ] Implement JWT token handling in API client
- [ ] Connect UI components to API endpoints
- [ ] Handle 401 Unauthorized responses with re-authentication flow

#### 2.3 User Experience Implementation
- [ ] Implement responsive design with Tailwind CSS
- [ ] Create task creation workflow
- [ ] Implement task viewing and filtering
- [ ] Add task editing and deletion functionality
- [ ] Implement completion status toggling

### Phase 3: Integration and Testing

#### 3.1 API Testing
- [ ] Test GET /api/{user_id}/tasks with valid JWT
- [ ] Test GET /api/{user_id}/tasks without JWT (should return 401)
- [ ] Test POST /api/{user_id}/tasks for task creation
- [ ] Test user isolation (one user accessing another's tasks should return 403)
- [ ] Test task filtering by status (pending, completed)
- [ ] Test task sorting by different criteria

#### 3.2 Frontend Integration Testing
- [ ] Test login with Better Auth
- [ ] Verify TaskList loads tasks correctly
- [ ] Test task creation through the UI
- [ ] Test task editing functionality
- [ ] Verify task completion toggling
- [ ] Test task deletion
- [ ] Verify no console errors during operation

#### 3.3 Security Testing
- [ ] Verify JWT required on all endpoints
- [ ] Test user isolation enforcement (403 when accessing other user's data)
- [ ] Verify user_id filtering on all queries
- [ ] Test proper HTTP status codes

### Phase 4: Containerization and Deployment

#### 4.1 Docker Configuration
- [ ] Create Dockerfile for backend (FastAPI app)
- [ ] Create Dockerfile for frontend (Next.js app)
- [ ] Configure docker-compose.yml with both services
- [ ] Set up environment variable propagation
- [ ] Configure ports (frontend: 3000, backend: 8000)

#### 4.2 Environment Configuration
- [ ] Verify backend/.env has DATABASE_URL
- [ ] Verify backend/.env has BETTER_AUTH_SECRET
- [ ] Verify frontend/.env.local has NEXT_PUBLIC_API_URL
- [ ] Verify frontend/.env.local has NEXT_PUBLIC_BETTER_AUTH_SECRET
- [ ] Ensure .env files are in .gitignore

#### 4.3 Documentation Updates
- [ ] Update README.md with setup instructions
- [ ] Document all API endpoints
- [ ] Document environment variables
- [ ] Document database schema
- [ ] Update CLAUDE.md files if needed

## Risk Assessment & Mitigation

### Risk 1: Virtual Environment Not Activated
- **Impact**: ModuleNotFoundError on backend
- **Mitigation**: Checklist to verify venv activated before running
- **Status**: ✅ Addressed in constitution principle

### Risk 2: JWT Secret Mismatch
- **Impact**: 401 unauthorized on all endpoints
- **Mitigation**: Verify BETTER_AUTH_SECRET matches on frontend and backend
- **Status**: ✅ Addressed in implementation plan

### Risk 3: Database Connection Failure
- **Impact**: Backend crashes on startup
- **Mitigation**: Test DATABASE_URL connection string in .env before deployment
- **Status**: ✅ Addressed in implementation plan

### Risk 4: User Isolation Not Enforced
- **Impact**: Security vulnerability - users see each other's data
- **Mitigation**: Constitution requires user_id filtering on every query; test user isolation specifically
- **Status**: ✅ Addressed in constitution principle

### Risk 5: CORS Issues
- **Impact**: Frontend cannot call backend API
- **Mitigation**: Configure CORS middleware with correct frontend URL
- **Status**: ✅ Will be addressed during implementation

## Acceptance Criteria Verification Checklist

### From task-crud specifications:
- [ ] Create Task: Title required (1-200 chars), description optional (max 1000), task associated with user
- [ ] View Tasks: Only user's tasks shown, display title/status/created, filtering by status supported
- [ ] Update Task: User can modify their own tasks, cannot modify others
- [ ] Delete Task: User can delete their own tasks, cannot delete others
- [ ] Complete Task: User can toggle completion status of their tasks
- [ ] User Isolation: No cross-user data leakage, 403 on unauthorized access
- [ ] JWT Auth: All endpoints require Bearer token, 401 on missing/invalid token
- [ ] API Contract: All endpoints match @specs/api/rest-endpoints.md
- [ ] Database: Schema matches @specs/database/schema.md
- [ ] Frontend: Responsive, uses TypeScript, Tailwind CSS, api.* only

### From authentication specifications:
- [ ] User registration with Better Auth
- [ ] User login with JWT token issuance
- [ ] JWT token verification on every API request
- [ ] Token expiry enforcement (7 days)
- [ ] Same BETTER_AUTH_SECRET in frontend and backend
- [ ] Stateless authentication (no server-side session storage)
- [ ] User ID from JWT matches URL user_id

## Timeline Estimates

### Phase 0: Project Setup (1-2 days)
- Environment configuration and repository setup

### Phase 1: Backend Implementation (3-4 days)
- Database models, authentication, and API endpoints

### Phase 2: Frontend Implementation (3-4 days)
- UI components and API integration

### Phase 3: Integration and Testing (2-3 days)
- API testing, frontend integration, and security testing

### Phase 4: Containerization and Deployment (1-2 days)
- Docker configuration and documentation updates

**Total Estimated Timeline: 10-15 days**

## Success Metrics

### From task-crud specifications:
- [ ] Users can create a new task in under 3 seconds
- [ ] Users can view their task list in under 2 seconds
- [ ] 99% of authenticated requests successfully return the correct user's tasks
- [ ] 0% of requests allow users to access another user's tasks
- [ ] 95% of users successfully complete task creation on their first attempt

### From authentication specifications:
- [ ] 95% of registration attempts complete successfully within 5 seconds
- [ ] 95% of login attempts complete successfully within 3 seconds
- [ ] 99% of API requests with valid JWT tokens are processed successfully
- [ ] 100% of API requests with invalid or missing JWT tokens are rejected
- [ ] 99% of users can successfully access the application after authentication