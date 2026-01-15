# Data Model: AI Chatbot with MCP Tools Integration

## Overview
This document defines the data models required for the AI Chatbot with MCP Tools Integration feature, extending the existing schema with Conversation and Message models.

## Entity: Conversation
Represents a single conversation thread between a user and the AI assistant.

### Fields
- `id`: integer (primary key) - Unique identifier for the conversation
- `user_id`: string (foreign key -> users.id) - Links the conversation to a user
- `created_at`: timestamp - When the conversation was started
- `updated_at`: timestamp - When the conversation was last updated

### Relationships
- Belongs to one user (user_id → users.id)
- Has many messages (one-to-many with messages table)

### Validation Rules
- `user_id` must reference a valid user in the users table
- All queries must be filtered by user_id for security

## Entity: Message
Represents an individual message within a conversation.

### Fields
- `id`: integer (primary key) - Unique identifier for the message
- `conversation_id`: integer (foreign key -> conversations.id) - Links the message to a conversation
- `user_id`: string (foreign key -> users.id) - Links the message to a user (for security)
- `role`: string (required, values: "user"|"assistant") - The role of the message sender
- `content`: text (required) - The content of the message
- `created_at`: timestamp - When the message was created

### Relationships
- Belongs to one conversation (conversation_id → conversations.id)
- Belongs to one user (user_id → users.id)

### Validation Rules
- `conversation_id` must reference a valid conversation in the conversations table
- `user_id` must reference a valid user in the users table
- `role` must be either "user" or "assistant"
- `content` must not be empty
- All queries must be filtered by user_id for security

## Entity: Task (Existing - Extended)
Represents a user's task (existing model with potential extensions for chatbot functionality).

### Fields
- `id`: integer (primary key) - Unique identifier for the task
- `user_id`: string (foreign key -> users.id) - Links the task to a user
- `title`: string (required, 1-200 characters) - Task title
- `description`: text (optional, max 1000 characters) - Task description
- `completed`: boolean (default: false) - Whether the task is completed
- `created_at`: timestamp - When the task was created
- `updated_at`: timestamp - When the task was last updated

### Relationships
- Belongs to one user (user_id → users.id)

### Validation Rules
- `user_id` must reference a valid user in the users table
- `title` must be between 1-200 characters
- `description` must be no more than 1000 characters if provided
- All queries must be filtered by user_id for security

## State Transitions

### Task State Transitions
- `pending` → `completed` (when complete_task tool is called)
- `completed` → `pending` (when update_task tool changes completed status)

### Message State Transitions
- `created` → `persisted` (when message is stored in database)

## Indexes

### conversations table
- `conversations.user_id` - Required for fast user filtering
- `conversations.updated_at` - Required for conversation ordering

### messages table
- `messages.conversation_id` - Required for conversation history retrieval
- `messages.user_id` - Required for user isolation
- `messages.created_at` - Required for message ordering

### tasks table (existing)
- `tasks.user_id` - Required for fast user filtering
- `tasks.completed` - Required for status filtering

## Security Constraints

### User Isolation
- Every query must be filtered by user_id
- Users can only access/modify their own conversations, messages, and tasks
- Backend enforces ownership on every CRUD operation
- Each user only sees their own data (strict user isolation)

### Foreign Key Constraints
- `conversations.user_id` references `users.id`
- `messages.conversation_id` references `conversations.id`
- `messages.user_id` references `users.id`
- `tasks.user_id` references `users.id`