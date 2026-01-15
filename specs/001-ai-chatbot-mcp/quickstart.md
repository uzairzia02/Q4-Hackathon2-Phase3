# Quickstart: AI Chatbot with MCP Tools Integration

## Overview
This guide provides a quick overview of how to set up and run the AI Chatbot with MCP Tools Integration feature.

## Prerequisites
- Python 3.11+
- Node.js 18+ and npm
- uv package manager (for Python dependencies)
- Access to OpenAI API
- Neon PostgreSQL database
- Better Auth account

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <repository-url>
cd hackathon-todo
```

### 2. Backend Setup
```bash
# Navigate to backend directory
cd backend

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies using uv
uv pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your database URL, OpenAI API key, and Better Auth secret
```

### 3. Frontend Setup
```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install
```

### 4. Database Setup
```bash
# From the backend directory
cd backend

# Run database migrations to create Conversation and Message tables
python -m alembic upgrade head
```

### 5. Run the Applications

#### Backend
```bash
# From the backend directory
cd backend
uvicorn main:app --reload --port 8000
```

#### Frontend
```bash
# From the frontend directory
cd frontend
npm run dev
```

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

The AI agent can use the following MCP tools:

1. `add_task(user_id, title, description)` - Creates a new task
2. `list_tasks(user_id, status)` - Returns user's tasks (status: "all", "pending", "completed")
3. `complete_task(user_id, task_id)` - Marks a task as completed
4. `delete_task(user_id, task_id)` - Removes a task
5. `update_task(user_id, task_id, title, description)` - Modifies task properties

## Environment Variables

### Backend (.env)
- `DATABASE_URL` - Neon PostgreSQL connection string
- `OPENAI_API_KEY` - OpenAI API key for agent functionality
- `BETTER_AUTH_SECRET` - Better Auth secret for JWT verification
- `NEXT_PUBLIC_OPENAI_DOMAIN_KEY` - Domain key for OpenAI ChatKit (if applicable)

### Frontend (.env.local)
- `NEXT_PUBLIC_OPENAI_DOMAIN_KEY` - Domain key for OpenAI ChatKit
- `NEXT_PUBLIC_API_URL` - Backend API URL

## Testing

### Backend Tests
```bash
# From the backend directory
cd backend
pytest
```

### Frontend Tests
```bash
# From the frontend directory
cd frontend
npm test
```

## Troubleshooting

### Common Issues

1. **JWT Authentication Errors**: Ensure the `BETTER_AUTH_SECRET` matches between frontend and backend
2. **Database Connection Issues**: Verify the `DATABASE_URL` is correct and accessible
3. **OpenAI API Errors**: Check that the `OPENAI_API_KEY` is valid and has sufficient quota
4. **Rate Limiting**: Default is 100 requests per hour per user; adjust in rate limiting configuration if needed

## Next Steps

1. Review the detailed API documentation in the contracts directory
2. Explore the data models in the data-model.md file
3. Check the full implementation plan in plan.md
4. Look at the research findings in research.md