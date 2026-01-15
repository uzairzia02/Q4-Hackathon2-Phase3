# Chat Endpoint API Specification

## Endpoint
`POST /api/{user_id}/chat`

## Purpose
This endpoint allows authenticated users to send natural language messages to the AI chatbot and receive intelligent responses that may include task management operations.

## Request

### Path Parameters
- `user_id` (string, required): The unique identifier of the authenticated user

### Request Body
```json
{
  "conversation_id": 123,
  "message": "Add a task to buy groceries"
}
```

**Fields**:
- `conversation_id` (integer, optional): The ID of an existing conversation to continue. If omitted, a new conversation will be created.
- `message` (string, required): The natural language message from the user to be processed by the AI agent.

## Response

### Success Response (200 OK)
```json
{
  "conversation_id": 123,
  "response": "I've added the task 'buy groceries' to your list.",
  "tool_calls": [
    {
      "name": "add_task",
      "arguments": {
        "user_id": "user-123",
        "title": "buy groceries",
        "description": null
      },
      "result": {
        "id": 456,
        "title": "buy groceries",
        "completed": false
      }
    }
  ]
}
```

**Fields**:
- `conversation_id` (integer): The ID of the conversation (either the provided one or newly created)
- `response` (string): The AI-generated response to the user's message
- `tool_calls` (array of objects, optional): Array of MCP tools that were called as a result of processing the message, including their arguments and results

## Authentication Requirements
- All requests MUST include a valid JWT token in the Authorization header: `Authorization: Bearer <jwt-token>`
- The backend MUST verify the JWT token and extract the user identity
- The authenticated user_id MUST match the user_id in the path parameter
- If authentication fails or user_ids don't match, return 401 Unauthorized

## Error Cases

### 401 Unauthorized
- JWT token is missing, invalid, or expired
- Authenticated user_id does not match the path user_id

### 400 Bad Request
- Request body is malformed JSON
- Required fields are missing from the request body
- Invalid data types for fields

### 422 Unprocessable Entity
- The message content is empty or invalid
- Conversation ID is provided but doesn't belong to the user

### 500 Internal Server Error
- OpenAI API is unavailable
- Database operations fail
- MCP tools fail to execute

## Security Considerations
- All database queries MUST be filtered by user_id to ensure user isolation
- The system MUST validate that the authenticated user owns the conversation if conversation_id is provided
- Input validation SHOULD be performed on the message content to prevent injection attacks
- The system MUST not expose other users' data in responses

## Implementation Notes
- The server MUST be stateless - all conversation state is stored in the database
- User messages MUST be stored in the database before processing
- AI responses MUST be stored in the database before returning to the client
- The endpoint MUST support resuming conversations after server restarts by loading history from the database