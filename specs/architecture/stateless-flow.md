# Stateless Chat Request Flow Architecture

## Overview
This document describes the exact 7-step stateless request cycle for the chat endpoint. The architecture ensures that the server maintains no in-memory state for user sessions, with all conversation data persisted in the database.

## Stateless Request Cycle

### Step 1: Receive User Message
- The server receives a POST request to `/api/{user_id}/chat`
- Request includes JWT token in Authorization header, conversation_id (optional), and message content
- Server validates JWT token and verifies user_id matches the path parameter

### Step 2: Fetch Conversation History from Database
- Server queries the database to retrieve the conversation history
- If conversation_id is provided, fetch messages for that specific conversation
- If no conversation_id, create a new conversation record
- All queries are filtered by user_id to ensure user isolation
- Messages are ordered chronologically (oldest to newest)

### Step 3: Build Message Array for Agent
- Server constructs a message array combining the conversation history with the new user message
- Message array follows the format required by the OpenAI Agents SDK
- Each message includes role ("user" or "assistant") and content
- The array provides context for the AI agent to understand the conversation

### Step 4: Store User Message in Database
- Server creates a new Message record in the database with role="user"
- The message is associated with the conversation and user_id
- This ensures the user's message is persisted before processing
- The message is timestamped with the current time

### Step 5: Run OpenAI Agent with MCP Tools
- Server invokes the OpenAI agent with the message array and available MCP tools
- The agent interprets the user's natural language request
- The agent selects appropriate MCP tools (add_task, list_tasks, etc.) based on the request
- The agent executes the selected tools with appropriate parameters

### Step 6: Store Assistant Response in Database
- Server creates a new Message record in the database with role="assistant"
- The message contains the AI's response and is associated with the conversation and user_id
- If tool calls were made, the results are included in the assistant's response
- The message is timestamped with the current time

### Step 7: Return Response to Client
- Server constructs the response with conversation_id, response text, and tool_calls array
- The response is sent back to the client with appropriate HTTP status
- Client receives the AI's response and any tool execution results

## Key Architecture Principles

### No Server State
- The server maintains no in-memory session data for users
- All conversation state is stored in the database
- Server restarts do not affect conversation continuity
- Multiple server instances can handle requests without synchronization

### Full Persistence
- Every user message is stored in the database before processing
- Every assistant response is stored in the database before returning to client
- Conversation history is always available in the database
- No data is lost during server restarts or failures

### Resumability
- Conversations can be resumed after server restarts
- Clients can reconnect and continue conversations
- Message history is always retrieved from the database
- The system maintains conversation context across sessions

## Security Implementation
- Each database query is filtered by user_id
- Conversation access is validated against user_id ownership
- JWT tokens are validated for each request
- Users cannot access other users' conversations or tasks

## Error Handling
- If database access fails, appropriate error responses are returned
- If OpenAI API is unavailable, errors are handled gracefully
- If tool execution fails, errors are propagated to the user appropriately
- All operations maintain data consistency even during partial failures