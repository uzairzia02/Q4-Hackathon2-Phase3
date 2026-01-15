from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from typing import Optional
from db import get_session
from auth import get_current_user_id
from services.chat_service import chat_service
from middleware.rate_limiter import check_rate_limit
from utils.error_handlers import handle_error, validation_error
from pydantic import BaseModel


router = APIRouter()


class ChatRequest(BaseModel):
    conversation_id: Optional[int] = None
    message: str


class ChatResponse(BaseModel):
    conversation_id: int
    response: str
    tool_calls: list


@router.post("/chat", response_model=ChatResponse)
def chat(
    user_id: str = Depends(get_current_user_id),
    chat_request: ChatRequest = None,
    session: Session = Depends(get_session)
):
    """
    Handle chat requests from users
    Implements the exact 7-step stateless request cycle:
    1. Receive user message
    2. Fetch conversation history from database
    3. Build message array for agent
    4. Store user message in database
    5. Run OpenAI agent with MCP tools
    6. Store assistant response in database
    7. Return response to client
    """
    try:
        # Verify user_id format and validity
        if not user_id or not isinstance(user_id, str):
            raise validation_error("Invalid user_id provided")

        # Check rate limit
        check_rate_limit(None, user_id)

        # Verify that the user_id from the JWT matches the expected format
        # (Additional verification can be added here if needed)

        conversation_id = chat_request.conversation_id
        # If a conversation_id is provided but doesn't belong to the user,
        # create a new conversation instead of throwing an error
        if conversation_id:
            from services.conversation_service import get_conversation_by_id
            conversation = get_conversation_by_id(
                session=session,
                conversation_id=conversation_id,
                user_id=user_id
            )
            if not conversation:
                # If the conversation doesn't belong to the user, create a new one
                conversation_id = None

        # Process the message using the chat service
        result = chat_service.process_message(
            session=session,
            user_id=user_id,
            message=chat_request.message,
            conversation_id=conversation_id
        )

        return ChatResponse(
            conversation_id=result["conversation_id"],
            response=result["response"],
            tool_calls=result["tool_calls"]
        )

    except Exception as e:
        # Handle errors appropriately
        error = handle_error(
            error=e,
            user_message="An error occurred while processing your message",
            error_code="CHAT_PROCESSING_ERROR",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
        raise error


