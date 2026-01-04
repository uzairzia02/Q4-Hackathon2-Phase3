# Data Model Specification: hackathon-todo

## Overview
This document defines the data models for the hackathon-todo application, including entities, their attributes, relationships, and validation rules.

## Entities

### User
**Description**: Represents an authenticated user in the system. This entity is primarily managed by Better Auth.

**Attributes**:
- `id` (string, primary key): Unique identifier for the user
- `email` (string, unique): User's email address (required)
- `name` (string): User's name (optional)
- `created_at` (timestamp): When the account was created

**Validation Rules**:
- Email must be a valid email format
- Email must be unique across all users
- Name, if provided, must be between 1-100 characters

**Relationships**:
- One-to-many with Task (one user can have many tasks)

### Task
**Description**: Represents a user's task with properties for organization and tracking.

**Attributes**:
- `id` (integer, primary key): Unique identifier for the task
- `user_id` (string, foreign key): Links the task to a user (references User.id)
- `title` (string): Task title (required, 1-200 characters)
- `description` (text, optional): Task description (max 1000 characters)
- `completed` (boolean): Whether the task is completed (default: false)
- `created_at` (timestamp): When the task was created
- `updated_at` (timestamp): When the task was last updated

**Validation Rules**:
- Title is required and must be between 1-200 characters
- Description, if provided, must be no more than 1000 characters
- user_id must reference a valid user in the users table
- completed defaults to false if not specified

**Relationships**:
- Many-to-one with User (many tasks belong to one user)

## Relationships

### User → Task (One-to-Many)
- One user can have zero or many tasks
- Each task belongs to exactly one user
- Foreign key: Task.user_id references User.id
- All queries must filter by user_id to ensure data isolation

## State Transitions

### Task State Transitions
- **Created**: When a task is initially created, `completed` is set to `false`
- **Updated**: When a task is modified, `updated_at` is updated to the current timestamp
- **Completed**: When a task's status is toggled, `completed` changes from `false` to `true`
- **Reopened**: When a completed task is toggled, `completed` changes from `true` to `false`

## Database Constraints

### Primary Keys
- User.id: Unique identifier for each user
- Task.id: Unique identifier for each task

### Foreign Keys
- Task.user_id: References User.id to establish user-task relationship

### Unique Constraints
- User.email: Must be unique across all users

### Indexes
- `users.email` (unique index): For fast email lookups and uniqueness constraint
- `tasks.user_id` (index): Required for fast user filtering
- `tasks.completed` (index): Required for status filtering

## Data Validation

### Input Validation
- All user inputs must be validated before database insertion
- Title length: 1-200 characters
- Description length: 0-1000 characters
- Email format validation for user registration
- User ID existence validation when creating tasks

### Business Logic Validation
- Users can only access/modify their own tasks
- All queries must be filtered by user_id
- Task ownership must be verified on every operation
- JWT token user ID must match the requested user_id in API endpoints

## Security Considerations

### Data Isolation
- Every database query MUST be filtered by user_id
- Users can only access/modify their own tasks
- Backend enforces ownership on every CRUD operation
- Each user only sees their own tasks (strict user isolation)
- Task ownership enforced on every operation

### Access Control
- All database operations require valid JWT token verification
- User ID from JWT must match the user_id in database queries
- Return 401 Unauthorized for invalid/missing tokens
- Return 403 Forbidden for user ID mismatches