# Chatbot Integrator Skill

## Description
Guides the complete integration of a natural language chatbot into any project (e.g., FastAPI backend, Next.js frontend, SQLModel + Neon DB, Better Auth JWT). Follows this proven 5-step best-practice process from real projects:

1. Choose the right AI API provider (OpenAI, Cohere, Gemini, etc.) based on cost, tool/function calling support, and project needs.
2. Set up secure authentication and configuration (API keys in .env, JWT/Better Auth for user isolation, stateless design).
3. Handle user inputs intelligently (conversation history persistence in DB, natural language parsing, endpoint creation).
4. Implement comprehensive error handling (API quotas, invalid inputs, network failures, fallback messages, logging).
5. Thorough testing (unit tests for responses, end-to-end flows, edge cases like long contexts, ambiguous inputs, multi-user isolation).

## Output
- Step-by-step integration plan with realistic code snippets
- Required environment variables and setup instructions
- Common pitfalls and how to avoid/fix them
- Full testing checklist (unit + E2E)
- Verification steps to confirm the chatbot is fully functional

---

## 1. Choose the Right AI API Provider

### Considerations:
- **Cost**: Tokens in/out pricing, rate limits
- **Function Calling**: Support for tool/function calling for database operations
- **Latency**: Response time for real-time chat
- **Capabilities**: Context window size, model capabilities
- **Reliability**: Uptime SLAs

### Recommended Providers:
- **OpenAI**: Excellent function calling, mature ecosystem, higher cost
- **Cohere**: Good for enterprise, competitive pricing, strong RAG capabilities
- **Anthropic Claude**: Better reasoning, helpful for complex queries
- **Google Gemini**: Integrated with Google ecosystem, good for multimodal

### Decision Matrix Template:
```
Provider | Cost | Function Calling | Latency | Features | Score
OpenAI   | 3/5  | 5/5            | 4/5     | 5/5      | 4.25
Cohere   | 4/5  | 4/5            | 4/5     | 4/5      | 4.00
Gemini   | 4/5  | 3/5            | 4/5     | 4/5      | 3.75
```

---

## 2. Secure Authentication & Configuration Setup

### Environment Variables (.env):
```
# AI Provider API Keys
OPENAI_API_KEY=sk-...
COHERE_API_KEY=your-cohere-api-key
ANTHROPIC_API_KEY=your-anthropic-api-key
GOOGLE_API_KEY=your-google-api-key

# Database
DATABASE_URL=postgresql://...

# JWT/Better Auth
BETTER_AUTH_SECRET=your-secret-key
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:3000/api/auth

# Rate Limiting
RATE_LIMIT_REQUESTS_PER_MINUTE=60
```

### Backend Security Setup (FastAPI):
```python
from fastapi import Depends, HTTPException
from auth import get_current_user_id  # JWT validation
from db import get_session
from sqlmodel import Session

@router.post("/chat")
def chat_endpoint(
    user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    # Verify user identity from JWT
    # Use user_id for data isolation
    # Pass session for database operations
    pass
```

### Frontend Authentication (Next.js):
```typescript
// lib/api.ts
import { getCurrentUser } from '@/lib/auth';

export async function sendChatMessage(message: string) {
  const user = await getCurrentUser();

  const response = await fetch(`/api/${user.id}/chat`, {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${user.token}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ message })
  });

  return response.json();
}
```

---

## 3. Intelligent User Input Handling

### Conversation Persistence (SQLModel):
```python
class Conversation(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class Message(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    conversation_id: int = Field(foreign_key="conversation.id", index=True)
    user_id: str = Field(index=True)
    role: str  # "user" or "assistant"
    content: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
```

### Natural Language Processing:
```python
class ChatService:
    def __init__(self):
        self.tools = [
            {
                "name": "list_tasks",
                "description": "Get user's tasks",
                "parameters": {...}
            },
            {
                "name": "create_task",
                "description": "Create a new task",
                "parameters": {...}
            }
        ]

    def process_message(self, user_message: str, user_id: str):
        # Parse user intent
        # Call appropriate tools
        # Format response naturally
        pass
```

### Endpoint Creation (FastAPI):
```python
@router.post("/chat", response_model=ChatResponse)
def chat(
    user_id: str = Depends(get_current_user_id),
    chat_request: ChatRequest = None,
    session: Session = Depends(get_session)
):
    """
    Handle chat requests with 7-step stateless cycle:
    1. Receive user message
    2. Fetch conversation history from database
    3. Build message array for agent
    4. Store user message in database
    5. Run AI agent with tools
    6. Store assistant response in database
    7. Return response to client
    """
    result = chat_service.process_message(
        session=session,
        user_id=user_id,
        message=chat_request.message,
        conversation_id=chat_request.conversation_id
    )
    return ChatResponse(**result)
```

---

## 4. Comprehensive Error Handling

### Error Categories:
- **API Quotas**: Rate limits, usage caps
- **Invalid Inputs**: Malformed requests, unauthorized access
- **Network Failures**: Timeout, connectivity issues
- **AI Provider Errors**: Model unavailable, service outages

### Error Handling Implementation:
```python
class ChatErrorHandler:
    @staticmethod
    def handle_openai_errors(error: Exception) -> str:
        if "rate_limit_exceeded" in str(error):
            return "Rate limit exceeded. Please try again later."
        elif "invalid_request_error" in str(error):
            return "Invalid request. Please try rephrasing."
        return "Sorry, I'm experiencing technical difficulties."

    @staticmethod
    def handle_database_errors(error: Exception) -> str:
        logger.error(f"Database error: {error}")
        return "Database error occurred. Please try again."

    @staticmethod
    def handle_fallback_response(user_message: str) -> str:
        return f"I understand you said: '{user_message}'. I'm currently unable to process your request due to a technical issue. Could you try rephrasing?"

# In service layer
try:
    response = ai_client.chat(messages=messages, tools=tools)
except Exception as e:
    logger.error(f"AI API error: {e}")
    return ChatErrorHandler.handle_openai_errors(e)
```

### Logging Strategy:
```python
import logging
from utils.logging import setup_logging

logger = setup_logging(__name__)

def log_chat_interaction(user_id: str, user_message: str, response: str, tools_used: list = None):
    logger.info(f"Chat interaction - User: {user_id}, Message: {user_message[:50]}..., Tools: {len(tools_used) if tools_used else 0}")
```

---

## 5. Thorough Testing Approach

### Unit Tests:
```python
# test_chat_service.py
import pytest
from services.chat_service import ChatService

def test_process_simple_message():
    service = ChatService()
    result = service.process_message(
        user_id="test_user",
        message="Hello"
    )
    assert "response" in result
    assert len(result["response"]) > 0

def test_tool_execution():
    service = ChatService()
    # Mock tool call
    result = service.process_message(
        user_id="test_user",
        message="Create a task called 'test'"
    )
    # Verify tool was called and database updated
    assert result["tool_calls"][0]["name"] == "create_task"
```

### Integration Tests:
```python
# test_chat_endpoint.py
def test_chat_endpoint_authenticated():
    # Test with valid JWT
    response = client.post(
        "/api/test_user_id/chat",
        headers={"Authorization": f"Bearer {valid_token}"},
        json={"message": "Say hello"}
    )
    assert response.status_code == 200
    assert "response" in response.json()

def test_chat_endpoint_unauthorized():
    # Test without JWT
    response = client.post(
        "/api/test_user_id/chat",
        json={"message": "Say hello"}
    )
    assert response.status_code == 401
```

### E2E Tests:
```javascript
// e2e/chat.test.js
describe('Chatbot Integration', () => {
  test('should handle conversation flow', async () => {
    // Simulate user typing
    await page.type('#chat-input', 'Create task: Buy groceries');
    await page.click('#send-button');

    // Wait for response
    await page.waitForSelector('.assistant-message');
    const response = await page.textContent('.assistant-message');

    // Verify task was created
    await page.click('#tasks-tab');
    const taskExists = await page.textContent('.task-item').includes('Buy groceries');
    expect(taskExists).toBe(true);
  });
});
```

### Edge Case Tests:
```python
def test_long_conversation_context():
    # Test handling of very long conversation histories
    service = ChatService()
    long_history = [{"role": "user", "content": "Hello"}] * 100
    result = service.process_message(
        user_id="test_user",
        message="What did I say before?",
        conversation_history=long_history
    )
    # Should handle context length properly

def test_ambiguous_request():
    # Test handling of ambiguous requests
    result = service.process_message(
        user_id="test_user",
        message="Complete the task"  # Which task?
    )
    # Should ask for clarification
```

---

## Common Pitfalls & Solutions

### 1. Context Length Issues
**Problem**: Conversations getting too long, exceeding model context
**Solution**: Implement conversation history management
```python
def manage_conversation_context(messages: List[dict], max_length: int = 20):
    if len(messages) <= max_length:
        return messages
    # Keep first message (context) + last N messages
    return [messages[0]] + messages[-(max_length-1):]
```

### 2. Data Isolation Problems
**Problem**: Users seeing other users' data
**Solution**: Always validate user_id in requests
```python
def validate_user_access(session: Session, user_id: str, resource_user_id: str):
    if user_id != resource_user_id:
        raise HTTPException(status_code=403, detail="Access denied")
```

### 3. Tool Execution Failures
**Problem**: Tools fail silently or with confusing errors
**Solution**: Proper error propagation
```python
def execute_tool_safely(self, tool_name: str, **kwargs):
    try:
        return self.tools[tool_name](**kwargs)
    except Exception as e:
        logger.error(f"Tool {tool_name} failed: {e}")
        return {"error": str(e), "tool": tool_name}
```

---

## Verification Steps Checklist

### Pre-deployment:
- [ ] API keys properly configured in environment
- [ ] JWT authentication working for all endpoints
- [ ] Database connections established and tested
- [ ] Rate limiting implemented and tested
- [ ] Error handling covers all major error categories
- [ ] Unit tests passing (>90% coverage)
- [ ] Integration tests passing
- [ ] E2E tests passing

### Post-deployment:
- [ ] Health check endpoint returns 200
- [ ] Chat endpoint accepts messages and returns responses
- [ ] Conversation history persists between messages
- [ ] User isolation verified (user A can't access user B's data)
- [ ] Tool calling works (create/update/list tasks via chat)
- [ ] Error fallbacks work (API down, rate limited scenarios)
- [ ] Performance benchmarks met (response time < 2s)
- [ ] Load testing passed (concurrent users scenario)

### Production Monitoring:
- [ ] API usage metrics tracked
- [ ] Error rate monitoring
- [ ] Response time alerts
- [ ] Database performance monitoring
- [ ] Rate limit hit notifications
- [ ] User satisfaction metrics

---

## Questions for Clarification

Before implementing, please provide:
1. Which AI provider are you planning to use?
2. What specific functionality do you need (task management, data analysis, etc.)?
3. What's your expected user volume and traffic pattern?
4. Are there any compliance requirements (GDPR, HIPAA, etc.)?
5. What's your preferred deployment environment (cloud provider, containerization)?