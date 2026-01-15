# AI Chatbot with MCP Tools Integration - Documentation

## Overview
The AI Chatbot with MCP Tools Integration feature enables users to manage their todo lists using natural language commands. The system leverages OpenAI's Agents SDK to interpret user requests and execute MCP tools for task management operations. The architecture is stateless with all conversation data persisted in the database, ensuring conversations can be resumed after server restarts.

## Architecture
- **Frontend**: Next.js 16.0.10 with OpenAI ChatKit for conversational UI
- **Backend**: FastAPI with SQLModel, OpenAI Agents SDK, and MCP SDK
- **Database**: Neon Serverless PostgreSQL
- **Authentication**: Better Auth with JWT tokens
- **State Management**: Stateless architecture with database persistence

## API Endpoints
### Chat Endpoint
```
POST /api/{user_id}/chat
Authorization: Bearer <jwt-token>
```

Request body:
```json
{
  "conversation_id": 123,
  "message": "Add a task to buy groceries"
}
```

Response:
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

## MCP Tools Available
1. `add_task(user_id, title, description)` - Creates a new task
2. `list_tasks(user_id, status)` - Returns user's tasks (status: "all", "pending", "completed")
3. `complete_task(user_id, task_id)` - Marks a task as completed
4. `delete_task(user_id, task_id)` - Removes a task
5. `update_task(user_id, task_id, title, description)` - Modifies task properties

## Security Features
- JWT authentication with user_id verification
- Rate limiting (100 requests per hour per user)
- User isolation - users can only access their own data
- Token limit management (50 most recent messages)
- Detailed error handling with developer and user-friendly messages

## Environment Variables
### Backend (.env)
- `DATABASE_URL` - Neon PostgreSQL connection string
- `OPENAI_API_KEY` - OpenAI API key for agent functionality
- `BETTER_AUTH_SECRET` - Better Auth secret for JWT verification
- `NEXT_PUBLIC_OPENAI_DOMAIN_KEY` - Domain key for OpenAI ChatKit

### Frontend (.env.local)
- `NEXT_PUBLIC_OPENAI_DOMAIN_KEY` - Domain key for OpenAI ChatKit
- `NEXT_PUBLIC_API_URL` - Backend API URL

## Running the Application
### Backend
```bash
cd backend
uvicorn main:app --reload --port 8000
```

### Frontend
```bash
cd frontend
npm run dev
```