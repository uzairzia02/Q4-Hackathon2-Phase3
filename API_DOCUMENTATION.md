# API Documentation: hackathon-todo

## Overview

The hackathon-todo API provides endpoints for managing tasks in a multi-user environment. All endpoints require JWT authentication in the Authorization header.

## Authentication

All API endpoints require a valid JWT token in the Authorization header:

```
Authorization: Bearer <jwt_token>
```

## Base URL

```
http://localhost:8000/api
```

## Endpoints

### Tasks

#### List all tasks for a user

```
GET /{user_id}/tasks
```

**Parameters:**
- `status` (optional): Filter by status (all, pending, completed)
- `sort` (optional): Sort by criteria (created, title)

**Headers:**
- `Authorization: Bearer <jwt_token>`

**Response:**
- `200`: List of tasks
- `401`: Unauthorized
- `403`: Forbidden (user_id mismatch)

#### Create a new task

```
POST /{user_id}/tasks
```

**Headers:**
- `Authorization: Bearer <jwt_token>`
- `Content-Type: application/json`

**Request Body:**
```json
{
  "title": "Task title (required, 1-200 characters)",
  "description": "Task description (optional, max 1000 characters)"
}
```

**Response:**
- `201`: Created task object
- `400`: Bad request (validation errors)
- `401`: Unauthorized
- `403`: Forbidden (user_id mismatch)

#### Get a specific task

```
GET /{user_id}/tasks/{id}
```

**Headers:**
- `Authorization: Bearer <jwt_token>`

**Response:**
- `200`: Task object
- `401`: Unauthorized
- `403`: Forbidden (user_id mismatch)
- `404`: Task not found

#### Update a task

```
PUT /{user_id}/tasks/{id}
```

**Headers:**
- `Authorization: Bearer <jwt_token>`
- `Content-Type: application/json`

**Request Body:**
```json
{
  "title": "Updated task title (1-200 characters)",
  "description": "Updated task description (optional, max 1000 characters)"
}
```

**Response:**
- `200`: Updated task object
- `400`: Bad request (validation errors)
- `401`: Unauthorized
- `403`: Forbidden (user_id mismatch)
- `404`: Task not found

#### Delete a task

```
DELETE /{user_id}/tasks/{id}
```

**Headers:**
- `Authorization: Bearer <jwt_token>`

**Response:**
- `204`: Task successfully deleted
- `401`: Unauthorized
- `403`: Forbidden (user_id mismatch)
- `404`: Task not found

#### Toggle task completion

```
PATCH /{user_id}/tasks/{id}/complete
```

**Headers:**
- `Authorization: Bearer <jwt_token>`
- `Content-Type: application/json`

**Request Body:**
```json
{
  "completed": true
}
```

**Response:**
- `200`: Task object with updated completion status
- `400`: Bad request (validation errors)
- `401`: Unauthorized
- `403`: Forbidden (user_id mismatch)
- `404`: Task not found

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