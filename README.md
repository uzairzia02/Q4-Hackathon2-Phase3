# hackathon-todo

A full-stack web application that transforms a console-based todo app into a modern, multi-user web application with persistent storage and authentication.

## Features

- **Multi-user support**: Each user has their own private tasks
- **Task management**: Create, read, update, and delete tasks
- **Authentication**: Secure login and registration with JWT tokens
- **Responsive UI**: Works on desktop and mobile devices
- **Filtering and sorting**: Organize tasks by status and other criteria

## Technology Stack

- **Frontend**: Next.js 16.0.10 (App Router), TypeScript, Tailwind CSS
- **Backend**: FastAPI (Python), SQLModel ORM
- **Database**: Neon Serverless PostgreSQL
- **Authentication**: Better Auth with JWT tokens
- **Package Managers**: npm (frontend), uv (backend)
- **Containerization**: Docker with docker-compose.yml

## Prerequisites

- Node.js (v18 or higher)
- Python (v3.9 or higher)
- uv package manager for Python
- Docker and Docker Compose (for containerized deployment)
- A Neon Serverless PostgreSQL account

## Setup

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd hackathon-todo
```

### 2. Backend Setup

First, create and activate a virtual environment for the backend:

```bash
cd backend
uv venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

Install required packages:

```bash
uv add fastapi
uv add pydantic
uv add sqlmodel
uv add psycopg2
uv add uuid
uv add python-dotenv
uv add better-exceptions
```

Create a `.env` file in the backend directory with your database credentials:

```env
DATABASE_URL=your_neon_database_url_here
BETTER_AUTH_SECRET=your_better_auth_secret_here
```

### 3. Frontend Setup

Navigate to the frontend directory and install dependencies:

```bash
cd ../frontend
npm install
```

Create a `.env.local` file in the frontend directory:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:8000
NEXT_PUBLIC_BETTER_AUTH_SECRET=your_better_auth_secret_here
```

### 4. Run the Applications

#### Option A: Run Locally

Backend:
```bash
cd backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
uv run python main.py
```

Frontend:
```bash
cd frontend
npm run dev
```

#### Option B: Run with Docker

From the project root:
```bash
docker-compose up --build
```

## API Endpoints

All endpoints require JWT authentication in the Authorization header: `Authorization: Bearer <token>`

- `GET /api/{user_id}/tasks` - List all tasks for user
- `POST /api/{user_id}/tasks` - Create new task
- `GET /api/{user_id}/tasks/{id}` - Get task details
- `PUT /api/{user_id}/tasks/{id}` - Update task
- `DELETE /api/{user_id}/tasks/{id}` - Delete task
- `PATCH /api/{user_id}/tasks/{id}/complete` - Toggle completion

## Development

### Project Structure

```
hackathon-todo/
├── .spec-kit/config.yaml           (Spec-Kit configuration)
├── specs/                           (All specifications - central source of truth)
│   ├── overview.md
│   ├── architecture.md
│   ├── features/
│   ├── api/
│   ├── database/
│   └── ui/
├── CLAUDE.md                        (Root context for Claude Code)
├── frontend/                        (Next.js 16.0.10 app)
│   ├── CLAUDE.md
│   ├── src/
│   ├── public/
│   └── package.json
├── backend/                         (FastAPI application)
│   ├── CLAUDE.md
│   ├── main.py
│   ├── models.py
│   ├── routes/
│   ├── db.py
│   ├── .env                         (Database credentials, BETTER_AUTH_SECRET)
│   └── pyproject.toml
├── docker-compose.yml
└── README.md
```

### Key Principles

- Virtual Environment Mandatory for all Python execution
- JWT Authentication Enforcement on all endpoints
- User Isolation Requirement with user_id filtering
- Spec-Driven Development with reference to @specs/ files
- Monorepo Structure Compliance with exact directory structure
- Type Safety Enforcement with TypeScript strict and Python type hints