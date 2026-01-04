# API Specification: REST Endpoints

## Overview
All API endpoints require JWT authentication and follow the pattern `/api/{user_id}/tasks`. Every request must include a valid JWT token in the Authorization header.

## Authentication Requirements
- All endpoints require valid JWT token in Authorization header: `Authorization: Bearer <token>`
- Backend must verify JWT tokens and extract user identity for every request
- Return 401 Unauthorized for invalid/missing tokens
- User ID from JWT must match the user_id in the URL path

## Base Path
- `/api/`

## Endpoints

### GET /api/{user_id}/tasks
**Description**: List all tasks for authenticated user
**Authentication**: Required
**Parameters**:
- `status` (optional): "all" | "pending" | "completed" (default: "all")
- `sort` (optional): "created" | "title" | "due_date" (default: "created")

**Response**: 
- 200: Array of task objects
- 401: Unauthorized (invalid/missing token or user_id mismatch)

**Example Response**:
```json
[
  {
    "id": 1,
    "user_id": "user123",
    "title": "Sample task",
    "description": "Sample description",
    "completed": false,
    "created_at": "2025-01-01T00:00:00Z",
    "updated_at": "2025-01-01T00:00:00Z"
  }
]
```

### POST /api/{user_id}/tasks
**Description**: Create new task
**Authentication**: Required
**Request Body**:
```json
{
  "title": "Task title (required, 1-200 characters)",
  "description": "Task description (optional, max 1000 characters)"
}
```

**Response**:
- 201: Created task object
- 400: Bad request (validation errors)
- 401: Unauthorized (invalid/missing token or user_id mismatch)

**Example Response**:
```json
{
  "id": 1,
  "user_id": "user123",
  "title": "Sample task",
  "description": "Sample description",
  "completed": false,
  "created_at": "2025-01-01T00:00:00Z",
  "updated_at": "2025-01-01T00:00:00Z"
}
```

### GET /api/{user_id}/tasks/{id}
**Description**: Get task details
**Authentication**: Required

**Response**:
- 200: Task object
- 401: Unauthorized (invalid/missing token or user_id mismatch)
- 404: Task not found

**Example Response**:
```json
{
  "id": 1,
  "user_id": "user123",
  "title": "Sample task",
  "description": "Sample description",
  "completed": false,
  "created_at": "2025-01-01T00:00:00Z",
  "updated_at": "2025-01-01T00:00:00Z"
}
```

### PUT /api/{user_id}/tasks/{id}
**Description**: Update task
**Authentication**: Required
**Request Body**:
```json
{
  "title": "Updated task title (1-200 characters)",
  "description": "Updated task description (optional, max 1000 characters)"
}
```

**Response**:
- 200: Updated task object
- 400: Bad request (validation errors)
- 401: Unauthorized (invalid/missing token or user_id mismatch)
- 404: Task not found

**Example Response**:
```json
{
  "id": 1,
  "user_id": "user123",
  "title": "Updated task",
  "description": "Updated description",
  "completed": false,
  "created_at": "2025-01-01T00:00:00Z",
  "updated_at": "2025-01-02T00:00:00Z"
}
```

### DELETE /api/{user_id}/tasks/{id}
**Description**: Delete task
**Authentication**: Required

**Response**:
- 204: Task successfully deleted
- 401: Unauthorized (invalid/missing token or user_id mismatch)
- 404: Task not found

### PATCH /api/{user_id}/tasks/{id}/complete
**Description**: Toggle completion status
**Authentication**: Required
**Request Body**:
```json
{
  "completed": true
}
```

**Response**:
- 200: Task object with updated completion status
- 400: Bad request (validation errors)
- 401: Unauthorized (invalid/missing token or user_id mismatch)
- 404: Task not found

**Example Response**:
```json
{
  "id": 1,
  "user_id": "user123",
  "title": "Sample task",
  "description": "Sample description",
  "completed": true,
  "created_at": "2025-01-01T00:00:00Z",
  "updated_at": "2025-01-02T00:00:00Z"
}
```

## Error Responses
All error responses follow this format:
```json
{
  "detail": "Error message"
}
```

## Security Requirements
- Every database query MUST be filtered by user_id
- Users can only access/modify their own tasks
- Backend enforces ownership on every CRUD operation
- Each user only sees their own tasks (strict user isolation)
- Stateless JWT authentication (no shared DB session)
- Token-based user verification
- Filter all responses to only include authenticated user's data
- Task ownership enforced on every operation