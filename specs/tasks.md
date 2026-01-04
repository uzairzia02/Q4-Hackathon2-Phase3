# hackathon-todo Tasks

## Feature Overview

Transform a console-based todo app into a modern, multi-user web application with persistent storage and authentication. The implementation follows a spec-driven approach with a monorepo structure using Spec-Kit conventions.

## Dependencies

- **User Story 2 (View Tasks)** depends on **User Story 1 (Create Task)** for basic task functionality
- **User Story 3 (Update Task)** depends on **User Story 1 (Create Task)** for basic task functionality
- **User Story 4 (Delete Task)** depends on **User Story 1 (Create Task)** for basic task functionality
- All user stories depend on **Authentication System** for user isolation

## Parallel Execution Examples

- **Backend models** can be developed in parallel with **frontend components** (different layers)
- **Authentication endpoints** can be developed in parallel with **task CRUD endpoints** (different concerns)
- **UI components** for different user stories can be developed in parallel (different features)

## Implementation Strategy

- **MVP Scope**: Implement User Story 1 (Create Task) with basic authentication
- **Incremental Delivery**: Each user story builds on the previous with additional functionality
- **Test-Driven Development**: Each user story includes its acceptance scenarios as tests

---

## Phase 1: Setup

### Goal
Initialize the project structure and configure development environments for both frontend and backend.

- [X] T001 Create project directory structure per implementation plan
- [X] T002 Initialize git repository with appropriate .gitignore
- [X] T003 Create root CLAUDE.md file with project context
- [X] T004 Configure .spec-kit/config.yaml with project settings
- [X] T005 [P] Create backend directory and initial files
- [X] T006 [P] Create frontend directory using npx create-next-app@16.0.10
- [X] T007 [P] Create specs directory structure with subdirectories
- [X] T008 Create backend CLAUDE.md with backend context
- [X] T009 Create frontend CLAUDE.md with frontend context
- [X] T010 Create docker-compose.yml with service definitions

---

## Phase 2: Foundational

### Goal
Set up the foundational components that all user stories depend on: database models, authentication system, and API structure.

- [X] T011 [P] Set up Python virtual environment in backend directory
- [X] T012 [P] Install backend dependencies: fastapi, pydantic, sqlmodel, psycopg2, uuid, python-dotenv
- [X] T013 [P] Create pyproject.toml with project dependencies
- [X] T014 [P] Create backend/.env file with placeholder values
- [X] T015 [P] Set up database connection in backend/db.py
- [X] T016 [P] Create User model in backend/models/user.py (managed by Better Auth)
- [X] T017 [P] Create Task model in backend/models/task.py with user_id foreign key
- [X] T018 [P] Create database migration scripts in backend/migrations/
- [X] T019 [P] Set up Better Auth with JWT configuration in backend/auth.py
- [X] T020 [P] Create JWT token verification middleware in backend/middleware/auth.py
- [X] T021 [P] Create centralized API client in frontend/lib/api.ts
- [X] T022 [P] Configure CORS middleware in backend/main.py
- [X] T023 [P] Create error handling utilities in backend/utils/errors.py
- [X] T024 [P] Set up frontend authentication context in frontend/contexts/auth.tsx

---

## Phase 3: [US1] Create Task

### Goal
As an authenticated user, I want to create new tasks so that I can organize and track my work.

**Independent Test**: Can be fully tested by logging in as a user, creating a task, and verifying it appears in their task list without affecting other users' tasks.

#### Tests
- [X] T025 [US1] Test POST /api/{user_id}/tasks with valid JWT creates task for authenticated user
- [X] T026 [US1] Test POST /api/{user_id}/tasks without JWT returns 401 Unauthorized
- [X] T027 [US1] Test POST /api/{user_id}/tasks with invalid JWT returns 401 Unauthorized

#### Implementation
- [X] T028 [US1] Create POST /api/{user_id}/tasks endpoint in backend/routes/tasks.py
- [X] T029 [US1] Implement task creation service in backend/services/task_service.py
- [X] T030 [US1] Add input validation for task creation (title 1-200 chars, description max 1000 chars)
- [X] T031 [US1] Create TaskForm component in frontend/components/TaskForm.tsx
- [X] T032 [US1] Connect TaskForm to API client for task creation
- [X] T033 [US1] Implement success/error handling in TaskForm
- [X] T034 [US1] Add task creation to frontend UI workflow

---

## Phase 4: [US2] View Tasks

### Goal
As an authenticated user, I want to view my tasks so that I can see what I need to do.

**Independent Test**: Can be fully tested by logging in as a user, creating some tasks, and verifying they can see only their own tasks without seeing other users' tasks.

#### Tests
- [X] T035 [US2] Test GET /api/{user_id}/tasks with valid JWT returns only user's tasks
- [X] T036 [US2] Test GET /api/{user_id}/tasks with status filter returns filtered tasks
- [X] T037 [US2] Test GET /api/{user_id}/tasks without JWT returns 401 Unauthorized
- [X] T038 [US2] Test user isolation: one user accessing another's tasks returns 403 Forbidden

#### Implementation
- [X] T039 [US2] Create GET /api/{user_id}/tasks endpoint in backend/routes/tasks.py
- [X] T040 [US2] Implement task listing service in backend/services/task_service.py
- [X] T041 [US2] Add filtering by status (all, pending, completed) to task listing
- [X] T042 [US2] Add sorting by creation date, title, etc. to task listing
- [X] T043 [US2] Create TaskList component in frontend/components/TaskList.tsx
- [X] T044 [US2] Connect TaskList to API client for task retrieval
- [X] T045 [US2] Implement task filtering UI in frontend/components/TaskFilter.tsx
- [X] T046 [US2] Implement task sorting UI in frontend/components/TaskSorter.tsx
- [X] T047 [US2] Add user_id filtering to ensure data isolation

---

## Phase 5: [US3] Update Task

### Goal
As an authenticated user, I want to update my tasks so that I can modify details or mark them as completed.

**Independent Test**: Can be fully tested by logging in as a user, updating one of their tasks, and verifying the changes are saved without affecting other users' tasks.

#### Tests
- [X] T048 [US3] Test PUT /api/{user_id}/tasks/{id} updates task details for owner
- [X] T049 [US3] Test PATCH /api/{user_id}/tasks/{id}/complete toggles completion status
- [X] T050 [US3] Test PUT /api/{user_id}/tasks/{id} for non-owner returns 403 Forbidden
- [X] T051 [US3] Test PATCH /api/{user_id}/tasks/{id}/complete for non-owner returns 403 Forbidden

#### Implementation
- [X] T052 [US3] Create PUT /api/{user_id}/tasks/{id} endpoint in backend/routes/tasks.py
- [X] T053 [US3] Create PATCH /api/{user_id}/tasks/{id}/complete endpoint in backend/routes/tasks.py
- [X] T054 [US3] Implement task update service in backend/services/task_service.py
- [X] T055 [US3] Implement task completion toggle service in backend/services/task_service.py
- [X] T056 [US3] Add validation for task updates (title 1-200 chars, description max 1000 chars)
- [X] T057 [US3] Create TaskItem component with edit functionality in frontend/components/TaskItem.tsx
- [X] T058 [US3] Connect TaskItem to API client for task updates
- [X] T059 [US3] Implement completion toggle UI in TaskItem component
- [X] T060 [US3] Add user ownership validation to prevent unauthorized updates

---

## Phase 6: [US4] Delete Task

### Goal
As an authenticated user, I want to delete my tasks so that I can remove items I no longer need.

**Independent Test**: Can be fully tested by logging in as a user, deleting one of their tasks, and verifying it's removed without affecting other users' tasks.

#### Tests
- [X] T061 [US4] Test DELETE /api/{user_id}/tasks/{id} soft deletes task for owner
- [X] T062 [US4] Test DELETE /api/{user_id}/tasks/{id} for non-owner returns 403 Forbidden
- [X] T063 [US4] Test DELETE /api/{user_id}/tasks/{id} without JWT returns 401 Unauthorized
- [X] T064 [US4] Test soft-deleted tasks are not returned in GET /api/{user_id}/tasks

#### Implementation
- [X] T065 [US4] Create DELETE /api/{user_id}/tasks/{id} endpoint in backend/routes/tasks.py
- [X] T066 [US4] Implement task deletion service in backend/services/task_service.py
- [X] T067 [US4] Add soft delete functionality to Task model (deleted boolean field)
- [X] T068 [US4] Update task listing to exclude soft-deleted tasks
- [X] T069 [US4] Create TaskItem delete functionality in frontend/components/TaskItem.tsx
- [X] T070 [US4] Connect TaskItem delete to API client
- [X] T071 [US4] Implement confirmation dialog for task deletion
- [X] T072 [US4] Add user ownership validation to prevent unauthorized deletions

---

## Phase 7: [US5] User Authentication

### Goal
Implement user registration, login, and JWT token verification to secure the application.

**Independent Test**: Can be fully tested by registering a new user account, logging in, and verifying that authentication tokens are issued correctly.

#### Tests
- [X] T073 [US5] Test user registration creates account and returns JWT token
- [X] T074 [US5] Test user login with valid credentials returns JWT token
- [X] T075 [US5] Test JWT token verification on API requests
- [X] T076 [US5] Test expired JWT tokens return 401 Unauthorized

#### Implementation
- [X] T077 [US5] Set up Better Auth configuration for registration and login
- [X] T078 [US5] Implement JWT token issuance upon successful authentication
- [X] T079 [US5] Create authentication middleware to verify tokens on protected routes
- [X] T080 [US5] Configure 7-day token expiry
- [X] T081 [US5] Create AuthForm component in frontend/components/AuthForm.tsx
- [X] T082 [US5] Implement registration and login UI in AuthForm
- [X] T083 [US5] Connect AuthForm to Better Auth API
- [X] T084 [US5] Implement protected route handling in frontend
- [X] T085 [US5] Add token refresh mechanism

---

## Phase 8: Polish & Cross-Cutting Concerns

### Goal
Complete the application with UI enhancements, comprehensive error handling, security hardening, and deployment configuration.

#### UI Components
- [X] T086 Create Header component with navigation in frontend/components/Header.tsx
- [X] T087 Create Sidebar component with navigation in frontend/components/Sidebar.tsx
- [X] T088 Create Footer component in frontend/components/Footer.tsx
- [X] T089 Create reusable Button component in frontend/components/Button.tsx
- [X] T090 Create reusable Input component in frontend/components/Input.tsx
- [X] T091 Create Modal component in frontend/components/Modal.tsx
- [X] T092 Create Alert component in frontend/components/Alert.tsx
- [X] T093 Create Spinner component in frontend/components/Spinner.tsx
- [X] T094 Implement responsive design with Tailwind CSS

#### Security & Error Handling
- [X] T095 Implement comprehensive input validation on backend
- [X] T096 Add rate limiting for authentication endpoints
- [X] T097 Implement proper error responses (401, 403, 404, 422)
- [X] T098 Add logging for security events
- [X] T099 Ensure all database queries are filtered by user_id for data isolation
- [X] T100 Verify JWT token user ID matches URL user_id parameter

#### Testing & Documentation
- [X] T101 Write comprehensive API tests for all endpoints
- [X] T102 Write frontend integration tests
- [X] T103 Update README.md with setup and deployment instructions
- [X] T104 Document all API endpoints with examples
- [X] T105 Document environment variables requirements
- [X] T106 Create Dockerfile for backend service
- [X] T107 Create Dockerfile for frontend service
- [X] T108 Configure environment variable propagation in docker-compose.yml
- [X] T109 Test complete user workflow: register → login → create task → view tasks → update task → delete task