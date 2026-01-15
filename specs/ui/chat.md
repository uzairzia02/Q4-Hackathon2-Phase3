# Chat UI Specification

## Overview
The chat UI provides a conversational interface for users to interact with the AI task management assistant using natural language. The interface is built using OpenAI ChatKit and follows modern conversational UI patterns.

## Requirements

### Display Message History
- The UI MUST display the complete conversation history with alternating user and assistant messages
- Messages MUST be displayed in chronological order (oldest to newest)
- User messages SHOULD appear on the right side with a distinct styling
- Assistant messages SHOULD appear on the left side with a different styling
- The UI MUST handle long messages with appropriate text wrapping and scrolling

### Input Field
- The UI MUST provide a text input field for users to enter their messages
- The input field SHOULD support multi-line input for longer messages
- The input field MUST have a clear submit button or support Enter key submission
- The input field MUST show loading indicators when the AI is processing
- The input field MUST be disabled during AI processing to prevent duplicate submissions

### Loading States
- The UI MUST display loading indicators when the AI is processing a request
- Loading states SHOULD be visually distinct from regular messages
- The UI MUST show appropriate feedback when waiting for API responses
- Loading states MUST not block the view of existing conversation history

### Error Handling
- The UI MUST display clear error messages when API requests fail
- Error messages SHOULD be user-friendly and suggest possible solutions
- The UI MUST allow users to retry failed operations
- The UI MUST handle authentication errors appropriately with redirect to login

## Configuration

### OpenAI Domain Key
- The UI MUST use the `NEXT_PUBLIC_OPENAI_DOMAIN_KEY` environment variable for production deployment
- The domain key MUST be properly configured to allow the specific domain where the application is hosted
- The UI SHOULD provide clear instructions for administrators to add their domain to the OpenAI allowlist

### API Integration
- The UI MUST integrate with the centralized API client at `/lib/api.ts`
- All chat interactions MUST go through the POST `/api/{user_id}/chat` endpoint
- The UI MUST properly format requests with conversation_id and message fields
- The UI MUST handle the response format with conversation_id, response, and tool_calls

## User Experience

### Conversation Flow
- The UI SHOULD maintain conversation context across page refreshes if possible
- The UI MUST scroll to the latest message when new messages are added
- The UI SHOULD provide visual feedback when tool operations are performed
- The UI MUST clearly distinguish between AI responses and tool execution results

### Responsiveness
- The UI MUST be responsive and work well on mobile, tablet, and desktop devices
- Message bubbles SHOULD adapt to different screen sizes
- The input field MUST be easily accessible on all device sizes
- Loading states MUST be visible and clear on all screen sizes

## Security Considerations
- The UI MUST not expose other users' conversations
- The UI MUST validate that the user is authenticated before allowing chat interactions
- The UI MUST properly handle JWT token expiration and refresh
- The UI MUST sanitize message content to prevent XSS attacks

## Performance Requirements
- The UI SHOULD load initial conversation history quickly
- New messages SHOULD appear in the UI as soon as they are received
- The UI MUST efficiently handle long conversation histories without performance degradation
- The UI SHOULD implement appropriate caching strategies where possible

## Accessibility
- The UI MUST be accessible to users with disabilities
- Message history SHOULD be readable by screen readers
- Input fields MUST have proper labels and ARIA attributes
- The UI MUST support keyboard navigation