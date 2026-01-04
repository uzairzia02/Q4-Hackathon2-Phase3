# Database Specification: Schema

## Overview
The database schema for the hackathon-todo application includes tables for users (managed by Better Auth) and tasks with proper relationships and indexing for efficient queries.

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

## Relationships
- `tasks.user_id` references `users.id`
- Each task belongs to exactly one user
- Each user can have zero or many tasks

## Constraints
- `tasks.title` must be between 1-200 characters
- `tasks.description` must be no more than 1000 characters if provided
- `tasks.user_id` must reference a valid user in the users table
- All queries must be filtered by user_id to ensure data isolation

## Security Requirements
- Every database query MUST be filtered by user_id
- Users can only access/modify their own tasks
- Backend enforces ownership on every CRUD operation
- Each user only sees their own tasks (strict user isolation)
- Task ownership enforced on every operation

## Environment Variables
- `DATABASE_URL` - Neon PostgreSQL connection string
- All connections managed through SQLModel