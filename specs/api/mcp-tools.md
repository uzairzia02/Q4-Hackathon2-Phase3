# MCP Tools API Specification

## Overview
This document specifies the exact MCP (Model Context Protocol) tools that the AI agent can invoke to perform task management operations. Each tool enforces user isolation by requiring a user_id parameter and filtering operations by that user_id.

## Tool: add_task

### Purpose
Creates a new task for the specified user.

### Signature
`add_task(user_id: required string, title: required string, description: optional string)`

### Parameters
- `user_id` (string, required): The unique identifier of the user for whom to create the task
- `title` (string, required): The title of the task to create
- `description` (string, optional): An optional description for the task

### Return Format
```json
{
  "id": 123,
  "user_id": "user-123",
  "title": "buy groceries",
  "description": "get milk, bread, and eggs",
  "completed": false,
  "created_at": "2023-10-01T10:00:00Z",
  "updated_at": "2023-10-01T10:00:00Z"
}
```

### Error Handling
- Returns error if user_id doesn't match an existing user
- Returns error if title is empty or invalid
- Returns error if database operation fails

## Tool: list_tasks

### Purpose
Returns all tasks for the specified user, with optional filtering by status.

### Signature
`list_tasks(user_id: required string, status: optional string ["all"|"pending"|"completed"])`

### Parameters
- `user_id` (string, required): The unique identifier of the user whose tasks to retrieve
- `status` (string, optional): Filter tasks by status. Valid values are "all", "pending", or "completed". Defaults to "all" if not specified.

### Return Format
```json
[
  {
    "id": 123,
    "user_id": "user-123",
    "title": "buy groceries",
    "description": "get milk, bread, and eggs",
    "completed": false,
    "created_at": "2023-10-01T10:00:00Z",
    "updated_at": "2023-10-01T10:00:00Z"
  },
  {
    "id": 124,
    "user_id": "user-123",
    "title": "schedule meeting",
    "description": null,
    "completed": true,
    "created_at": "2023-10-01T09:00:00Z",
    "updated_at": "2023-10-01T11:00:00Z"
  }
]
```

### Error Handling
- Returns error if user_id doesn't match an existing user
- Returns error if status parameter has invalid value
- Returns empty array if user has no tasks

## Tool: complete_task

### Purpose
Marks a specific task as completed for the specified user.

### Signature
`complete_task(user_id: required string, task_id: required integer)`

### Parameters
- `user_id` (string, required): The unique identifier of the user who owns the task
- `task_id` (integer, required): The ID of the task to mark as completed

### Return Format
```json
{
  "id": 123,
  "user_id": "user-123",
  "title": "buy groceries",
  "description": "get milk, bread, and eggs",
  "completed": true,
  "created_at": "2023-10-01T10:00:00Z",
  "updated_at": "2023-10-01T12:00:00Z"
}
```

### Error Handling
- Returns error if user_id doesn't match an existing user
- Returns error if task_id doesn't exist
- Returns error if task doesn't belong to the specified user
- Returns error if database operation fails

## Tool: delete_task

### Purpose
Removes a specific task from the specified user's task list.

### Signature
`delete_task(user_id: required string, task_id: required integer)`

### Parameters
- `user_id` (string, required): The unique identifier of the user who owns the task
- `task_id` (integer, required): The ID of the task to delete

### Return Format
```json
{
  "success": true
}
```

### Error Handling
- Returns error if user_id doesn't match an existing user
- Returns error if task_id doesn't exist
- Returns error if task doesn't belong to the specified user
- Returns error if database operation fails

## Tool: update_task

### Purpose
Modifies properties of a specific task for the specified user.

### Signature
`update_task(user_id: required string, task_id: required integer, title: optional string, description: optional string)`

### Parameters
- `user_id` (string, required): The unique identifier of the user who owns the task
- `task_id` (integer, required): The ID of the task to update
- `title` (string, optional): New title for the task (if provided)
- `description` (string, optional): New description for the task (if provided)

### Return Format
```json
{
  "id": 123,
  "user_id": "user-123",
  "title": "buy groceries and household items",
  "description": "get milk, bread, eggs, and toilet paper",
  "completed": false,
  "created_at": "2023-10-01T10:00:00Z",
  "updated_at": "2023-10-01T14:00:00Z"
}
```

### Error Handling
- Returns error if user_id doesn't match an existing user
- Returns error if task_id doesn't exist
- Returns error if task doesn't belong to the specified user
- Returns error if both title and description are omitted
- Returns error if database operation fails

## Common Error Format
When any tool encounters an error, it returns a standardized error object:

```json
{
  "error": {
    "type": "validation_error",
    "message": "Task does not belong to the specified user"
  }
}
```

## Security Requirements
- All tools MUST validate that the user_id parameter matches the authenticated user
- All tools MUST filter database operations by the provided user_id
- Tools MUST NOT allow operations on tasks that don't belong to the specified user
- Tools MUST NOT expose information about other users' tasks