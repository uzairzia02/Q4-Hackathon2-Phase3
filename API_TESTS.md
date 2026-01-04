# API Tests for hackathon-todo

## Test Cases for Task Endpoints

### 1. GET /api/{user_id}/tasks with valid JWT
- **Given**: User is authenticated with valid JWT token
- **When**: User requests their task list
- **Then**: System returns only tasks associated with their user_id
- **Status**: 200 OK
- **Response**: Array of task objects

### 2. GET /api/{user_id}/tasks without JWT
- **Given**: User makes request without JWT token
- **When**: User requests their task list
- **Then**: System returns 401 Unauthorized error
- **Status**: 401 Unauthorized
- **Response**: Error message

### 3. POST /api/{user_id}/tasks (Create)
- **Given**: User is authenticated with valid JWT token
- **When**: User submits a new task with title
- **Then**: Task is created and associated with authenticated user's account
- **Status**: 201 Created
- **Response**: Created task object

### 4. User Isolation Test
- **Given**: User A has tasks, User B has different tasks
- **When**: User A requests User B's tasks
- **Then**: System returns 403 Forbidden response
- **Status**: 403 Forbidden
- **Response**: Error message

### 5. Task Filtering
- **Given**: Multiple tasks exist (pending and completed)
- **When**: User requests tasks with status filter
- **Then**: System returns only tasks matching specified status
- **Status**: 200 OK
- **Response**: Filtered array of task objects

### 6. Task Sorting
- **Given**: Multiple tasks with different titles exist
- **When**: User requests tasks with sort parameter
- **Then**: System returns tasks sorted by specified criteria
- **Status**: 200 OK
- **Response**: Sorted array of task objects

## Test Cases for Authentication

### 1. User Registration
- **Given**: User provides valid email and password
- **When**: User submits registration details
- **Then**: New account is created and authentication tokens are issued
- **Status**: 200 OK or 201 Created
- **Response**: User object and JWT token

### 2. User Login
- **Given**: User has valid account with correct credentials
- **When**: User provides correct email and password
- **Then**: Authentication tokens are issued and user is logged in
- **Status**: 200 OK
- **Response**: JWT token

### 3. JWT Token Verification
- **Given**: User has valid JWT token
- **When**: User makes API request with token in Authorization header
- **Then**: Request is processed and user's data is returned
- **Status**: 200 OK (for valid endpoints)
- **Response**: Requested data

### 4. Expired JWT Token
- **Given**: User has expired JWT token
- **When**: User makes API request with token
- **Then**: System returns 401 Unauthorized error
- **Status**: 401 Unauthorized
- **Response**: Error message

## Test Cases for Task Operations

### 1. Update Task
- **Given**: User is authenticated and owns the task
- **When**: User updates task details
- **Then**: Task is updated with new information
- **Status**: 200 OK
- **Response**: Updated task object

### 2. Delete Task
- **Given**: User is authenticated and owns the task
- **When**: User requests to delete a task
- **Then**: Task is marked as deleted but not permanently removed
- **Status**: 204 No Content
- **Response**: None

### 3. Toggle Completion
- **Given**: User is authenticated and owns the task
- **When**: User toggles task completion status
- **Then**: Task's completion status is updated
- **Status**: 200 OK
- **Response**: Updated task object

## Error Handling Tests

### 1. Invalid Task Title
- **Given**: User is authenticated
- **When**: User creates task with empty or too long title
- **Then**: System returns 422 Unprocessable Entity
- **Status**: 422 Unprocessable Entity
- **Response**: Validation error message

### 2. Access Non-existent Task
- **Given**: User is authenticated
- **When**: User requests non-existent task
- **Then**: System returns 404 Not Found
- **Status**: 404 Not Found
- **Response**: Error message

### 3. Unauthorized Task Access
- **Given**: User is authenticated
- **When**: User tries to access another user's task
- **Then**: System returns 403 Forbidden
- **Status**: 403 Forbidden
- **Response**: Error message