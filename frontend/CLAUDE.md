# Frontend Context for hackathon-todo

## Overview
This is the frontend component of the hackathon-todo application, built with Next.js 16.0.10. It provides a responsive user interface for task management with Better Auth integration.

## Technology Stack
- **Framework**: Next.js 16.0.10 (App Router)
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **Authentication**: Better Auth
- **Package Manager**: npm

## Architecture
- Component-based architecture with server components by default
- Client components only when interactivity is required
- Centralized API client in `/lib/api.ts` for all API calls
- JWT token handling in API client

## Key Features
- Task creation, viewing, updating, and deletion
- User authentication with Better Auth
- Responsive design with Tailwind CSS
- Task filtering and sorting capabilities

## Security
- No direct API calls from frontend - use centralized `/lib/api.ts` client only
- JWT token handling in API client
- Proper error handling for authentication failures

## Development Workflow
- Use TypeScript strict mode
- Follow Tailwind CSS for styling (no inline styles)
- Reference specifications in `specs/` before implementation
- Ensure all API calls go through centralized API client
- Test user isolation and authentication flow