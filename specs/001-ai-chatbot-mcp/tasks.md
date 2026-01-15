---

description: "Task list for AI Chatbot with MCP Tools Integration feature"
---

# Tasks: AI Chatbot with MCP Tools Integration

**Input**: Design documents from `/specs/001-ai-chatbot-mcp/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create backend project structure per implementation plan in backend/
- [X] T002 Create frontend project structure per implementation plan in frontend/
- [X] T003 [P] Initialize Python project with FastAPI, SQLModel, OpenAI Agents SDK, Official MCP SDK dependencies in backend/requirements.txt
- [X] T004 [P] Initialize TypeScript project with Next.js 16.0.10, OpenAI ChatKit dependencies in frontend/package.json
- [X] T005 [P] Configure linting and formatting tools for Python (black, ruff) and TypeScript (ESLint, Prettier)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [X] T006 Setup database schema and migrations framework with SQLModel in backend/db.py
- [X] T007 [P] Implement JWT authentication/authorization framework with Better Auth in backend/auth.py
- [X] T008 [P] Setup API routing and middleware structure in backend/main.py
- [X] T009 Create base models/entities that all stories depend on in backend/models.py
- [X] T010 Create database migrations for Conversation and Message models after adding them to models.py
- [X] T011 Configure error handling and logging infrastructure in backend/utils/
- [X] T012 Setup environment configuration management in backend/config.py
- [X] T013 [P] Create frontend API client in frontend/src/lib/api.ts
- [X] T014 [P] Setup rate limiting middleware in backend/middleware/rate_limiter.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Natural Language Task Management (Priority: P1) 🎯 MVP

**Goal**: Implement the core functionality that allows users to interact with their todo list using natural language commands to add, list, complete, delete, and update tasks.

**Independent Test**: Can be fully tested by sending natural language commands to the chat endpoint and verifying that the appropriate task operations are performed in the database, delivering the ability to manage tasks through conversation.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T015 [P] [US1] Contract test for POST /api/{user_id}/chat endpoint in backend/tests/test_contracts.py
- [ ] T016 [P] [US1] Integration test for natural language task operations in backend/tests/test_integration.py

### Implementation for User Story 1

- [X] T017 [P] [US1] Create Conversation model in backend/models.py
- [X] T018 [P] [US1] Create Message model in backend/models.py
- [X] T019 [US1] Implement ConversationService in backend/services/conversation_service.py
- [X] T020 [US1] Implement MessageService in backend/services/message_service.py
- [X] T021 [US1] Implement ChatService in backend/services/chat_service.py
- [X] T022 [US1] Initialize MCP server with Official MCP SDK and register the 5 tools (add_task, list_tasks, complete_task, delete_task, update_task) in backend/mcp_server.py
- [X] T023 [US1] Create OpenAI agent implementation with connection to registered MCP tools in backend/agents/chat_agent.py
- [X] T024 [US1] Create agent runner logic in backend/agents/agent_runner.py
- [X] T025 [US1] Implement exact 7-step stateless request cycle in backend/routes/chat.py: 1. Receive user message 2. Fetch conversation history from database 3. Build message array for agent 4. Store user message in database 5. Run OpenAI agent with MCP tools 6. Store assistant response in database 7. Return response to client
- [X] T026 [US1] Ensure chat endpoint returns exact response format { conversation_id, response, tool_calls: [...] } as specified in API contract
- [X] T027 [US1] Add logging for chat operations
- [X] T028 [US1] Configure NEXT_PUBLIC_OPENAI_DOMAIN_KEY in frontend/.env.local for OpenAI ChatKit
- [X] T029 [US1] Wrap app with ChatKit provider and inject domain key in frontend/src/app/providers.tsx
- [X] T030 [US1] Create frontend chat components using OpenAI ChatKit in frontend/src/components/Chat.tsx
- [X] T031 [US1] Connect frontend to backend chat API in frontend/src/services/chatService.ts

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Persistent Conversation Context (Priority: P1)

**Goal**: Implement functionality to maintain conversation context across multiple interactions so users can have continuous, coherent conversations without losing track of previous exchanges.

**Independent Test**: Can be fully tested by starting a conversation, performing multiple exchanges, then simulating a server restart and resuming the conversation, delivering the ability to continue conversations seamlessly.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [X] T032 [P] [US2] Contract test for conversation persistence in backend/tests/test_contracts.py
- [X] T033 [P] [US2] Integration test for conversation resumption after server restart in backend/tests/test_integration.py

### Implementation for User Story 2

- [X] T034 [P] [US2] Enhance Conversation model with proper indexing in backend/models.py
- [X] T035 [P] [US2] Enhance Message model with proper indexing in backend/models.py
- [X] T036 [US2] Implement conversation history loading logic in backend/services/conversation_service.py
- [X] T037 [US2] Implement message history loading logic in backend/services/message_service.py
- [X] T038 [US2] Update chat endpoint to load conversation history before processing in backend/routes/chat.py
- [X] T039 [US2] Implement conversation context management in backend/agents/chat_agent.py
- [X] T040 [US2] Add conversation resumption logic after server restart in backend/services/chat_service.py
- [X] T041 [US2] Update frontend to maintain conversation state across page refreshes in frontend/src/components/Chat.tsx

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Intelligent Tool Selection and Chaining (Priority: P2)

**Goal**: Implement AI functionality to intelligently select and chain appropriate tools based on natural language requests so complex operations can be performed efficiently with minimal user intervention.

**Independent Test**: Can be fully tested by sending complex natural language requests that require multiple operations, verifying that the AI correctly selects and chains the appropriate tools, delivering the ability to perform complex operations with simple commands.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [X] T042 [P] [US3] Contract test for tool chaining operations in backend/tests/test_contracts_us3.py
- [X] T043 [P] [US3] Integration test for complex natural language requests requiring multiple operations in backend/tests/test_integration_us3.py

### Implementation for User Story 3

- [X] T044 [P] [US3] Enhance MCP tools with intelligent selection logic in backend/mcp_server.py
- [X] T045 [US3] Implement tool chaining logic in backend/agents/chat_agent.py
- [X] T046 [US3] Add confirmation prompts for destructive operations in backend/agents/chat_agent.py
- [X] T047 [US3] Implement ambiguous request handling with user clarification in backend/agents/chat_agent.py
- [X] T048 [US3] Update chat endpoint to handle multi-step operations in backend/routes/chat.py
- [X] T049 [US3] Add frontend indicators for multi-step operations in frontend/src/components/Chat.tsx

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Secure Multi-User Isolation (Priority: P1)

**Goal**: Implement strict user isolation to ensure tasks and conversations are completely isolated from other users so personal information and task data remains private and secure.

**Independent Test**: Can be fully tested by having multiple users interact with the system simultaneously, verifying that each user only sees their own data, delivering secure multi-user functionality.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [X] T050 [P] [US4] Contract test for user isolation in backend/tests/test_contracts_us4.py
- [X] T051 [P] [US4] Integration test for multi-user data access in backend/tests/test_integration_us4.py

### Implementation for User Story 4

- [X] T052 [P] [US4] Add user_id validation to all MCP tools in backend/mcp_server.py
- [X] T053 [P] [US4] Add user_id validation to conversation operations in backend/services/conversation_service.py
- [X] T054 [P] [US4] Add user_id validation to message operations in backend/services/message_service.py
- [X] T055 [US4] Implement user_id verification in chat endpoint in backend/routes/chat.py
- [X] T056 [US4] Add database query filtering by user_id in all services
- [X] T057 [US4] Add security tests for cross-user data access in backend/tests/test_security.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T058 [P] Documentation updates in docs/
- [X] T059 Code cleanup and refactoring
- [X] T060 Performance optimization across all stories
- [X] T061 [P] Additional unit tests (if requested) in backend/tests/unit/
- [X] T062 Security hardening
- [X] T063 Run quickstart.md validation
- [X] T064 Add token limit management (50 most recent messages) in backend/services/conversation_service.py
- [X] T065 Implement rate limiting of 100 requests per hour per user in backend/middleware/rate_limiter.py
- [X] T066 Add detailed error messages with codes for developers in backend/utils/error_handlers.py
- [X] T067 Add user-friendly error messages in frontend/src/components/Chat.tsx

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for POST /api/{user_id}/chat endpoint in backend/tests/test_contracts.py"
Task: "Integration test for natural language task operations in backend/tests/test_integration.py"

# Launch all models for User Story 1 together:
Task: "Create Conversation model in backend/models.py"
Task: "Create Message model in backend/models.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence