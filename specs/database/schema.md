# Database Specification: Schema

## Overview
The database schema for the hackathon-todo application includes tables for users (managed by Better Auth), tasks, and conversation data with proper relationships and indexing for efficient queries. The schema supports stateless operation by persisting all conversation state in the database.

## Database
- **Database**: Neon Serverless PostgreSQL
- **ORM**: SQLModel
- **Connection**: Managed through environment variable DATABASE_URL

## Tables

### users (Managed by Better Auth)
This table is managed by Better Auth and contains user account information.

**Columns**:
- `id`: string (primary key) - Unique identifier for the user
- `email`: string (unique) - User's email address
- `name`: string - User's name
- `created_at`: timestamp - When the account was created

**Indexes**:
- `users.email` (unique) - For fast email lookups and uniqueness constraint

### tasks
This table stores the tasks for each user.

**Columns**:
- `id`: integer (primary key) - Unique identifier for the task
- `user_id`: string (foreign key -> users.id) - Links the task to a user
- `title`: string (required, 1-200 characters) - Task title
- `description`: text (optional, max 1000 characters) - Task description
- `completed`: boolean (default: false) - Whether the task is completed
- `created_at`: timestamp - When the task was created
- `updated_at`: timestamp - When the task was last updated

**Indexes**:
- `tasks.user_id` - Required for fast user filtering
- `tasks.completed` - Required for status filtering

### conversations
This table stores conversation metadata for the AI chatbot feature.

**Columns**:
- `id`: integer (primary key) - Unique identifier for the conversation
- `user_id`: string (foreign key -> users.id) - Links the conversation to a user
- `created_at`: timestamp - When the conversation was started
- `updated_at`: timestamp - When the conversation was last updated

**Indexes**:
- `conversations.user_id` - Required for fast user filtering
- `conversations.updated_at` - Required for conversation ordering

### messages
This table stores individual messages within conversations.

**Columns**:
- `id`: integer (primary key) - Unique identifier for the message
- `conversation_id`: integer (foreign key -> conversations.id) - Links the message to a conversation
- `user_id`: string (foreign key -> users.id) - Links the message to a user (for security)
- `role`: string (required, values: "user"|"assistant") - The role of the message sender
- `content`: text (required) - The content of the message
- `created_at`: timestamp - When the message was created

**Indexes**:
- `messages.conversation_id` - Required for conversation history retrieval
- `messages.user_id` - Required for user isolation
- `messages.created_at` - Required for message ordering

## Relationships
- `tasks.user_id` references `users.id`
- `conversations.user_id` references `users.id`
- `messages.conversation_id` references `conversations.id`
- `messages.user_id` references `users.id`
- Each task belongs to exactly one user
- Each conversation belongs to exactly one user
- Each message belongs to exactly one conversation and one user
- Each user can have zero or many tasks, conversations, and messages

## Constraints
- `tasks.title` must be between 1-200 characters
- `tasks.description` must be no more than 1000 characters if provided
- `tasks.user_id` must reference a valid user in the users table
- `conversations.user_id` must reference a valid user in the users table
- `messages.conversation_id` must reference a valid conversation in the conversations table
- `messages.user_id` must reference a valid user in the users table
- `messages.role` must be either "user" or "assistant"
- All queries must be filtered by user_id to ensure data isolation

## Security Requirements
- Every database query MUST be filtered by user_id
- Users can only access/modify their own tasks, conversations, and messages
- Backend enforces ownership on every CRUD operation
- Each user only sees their own data (strict user isolation)
- Task, conversation, and message ownership enforced on every operation
- Conversation and message access requires both conversation ownership and user authentication

## Environment Variables
- `DATABASE_URL` - Neon PostgreSQL connection string
- All connections managed through SQLModel