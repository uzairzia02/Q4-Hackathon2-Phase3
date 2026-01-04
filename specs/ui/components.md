# UI Specification: Components

## Overview
The frontend of the hackathon-todo application uses Next.js 16.0.10 with TypeScript and Tailwind CSS. The UI follows a component-based architecture with server components as the default and client components only when interactivity is required.

## Technology Stack
- **Framework**: Next.js 16.0.10 (App Router)
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **Authentication**: Better Auth integration

## Component Architecture

### Default Approach
- Use Server Components by default for better performance and SEO
- Use Client Components only when interactivity is required (e.g., forms, real-time updates)

### Component Organization
- `/components/` - Reusable UI components
- `/app/` - Pages and layouts using App Router
- `/lib/api.ts` - Centralized API client with JWT token handling

## Component Structure

### Layout Components
- `RootLayout` - Root layout component with global styles and metadata
- `Header` - Application header with navigation and user authentication controls
- `Sidebar` - Navigation sidebar for different sections of the app
- `Footer` - Application footer with additional links and information

### Authentication Components
- `AuthForm` - Login and registration form component
- `UserMenu` - User profile dropdown menu with logout option
- `ProtectedRoute` - Higher-order component to protect routes requiring authentication

### Task Management Components
- `TaskList` - Displays a list of tasks with filtering and sorting options
- `TaskItem` - Individual task display with title, description, and completion status
- `TaskForm` - Form for creating and editing tasks
- `TaskFilter` - Component for filtering tasks by status (all, pending, completed)
- `TaskSorter` - Component for sorting tasks by different criteria

### UI Elements
- `Button` - Reusable button component with different styles
- `Input` - Form input component with validation
- `Modal` - Modal dialog component for forms and confirmations
- `Alert` - Alert and notification component
- `Spinner` - Loading spinner component

## Styling Standards
- **Framework**: Tailwind CSS exclusively
- **No Inline Styles**: Prohibited - all styling through Tailwind classes
- **Pattern Consistency**: Follow existing component patterns
- **Responsive Design**: Mobile-first approach required

## API Integration
- **Centralized Client**: All API calls must go through `/lib/api.ts`
- **JWT Token Handling**: API client must attach JWT token to every request header
- **Error Handling**: Must handle 401 Unauthorized responses with re-authentication flow
- **Type Safety**: Request/response types must match backend Pydantic models

## API Client Requirements
The frontend must use a centralized API client that:
- Attaches JWT token to every request header
- Handles 401 Unauthorized responses (re-authentication flow)
- Provides request/response types matching backend Pydantic models
- Follows the API endpoint specifications in @specs/api/rest-endpoints.md

## Security Requirements
- No direct API calls from frontend - use centralized `/lib/api.ts` client only
- JWT tokens must be handled securely
- User data isolation must be maintained at the UI level
- Proper error handling for authentication failures