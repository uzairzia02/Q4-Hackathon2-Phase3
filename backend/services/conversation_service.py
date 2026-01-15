from sqlmodel import Session, select
from typing import List, Optional, Dict, Any
from models import Conversation, Message
from utils.error_handlers import validation_error
from config import settings


def create_conversation(*, session: Session, user_id: str) -> Conversation:
    """
    Create a new conversation for the user
    """
    # Validate user_id
    if not user_id or not isinstance(user_id, str):
        raise ValueError("Invalid user_id provided")

    conversation = Conversation(user_id=user_id)
    session.add(conversation)
    session.commit()
    session.refresh(conversation)
    return conversation


def get_conversation_by_id(*, session: Session, conversation_id: int, user_id: str) -> Optional[Conversation]:
    """
    Get a conversation by ID for the specified user
    """
    # Validate user_id
    if not user_id or not isinstance(user_id, str):
        raise ValueError("Invalid user_id provided")

    # Validate conversation_id
    if not conversation_id or not isinstance(conversation_id, int):
        raise ValueError("Invalid conversation_id provided")

    statement = select(Conversation).where(
        Conversation.id == conversation_id,
        Conversation.user_id == user_id
    )
    conversation = session.exec(statement).first()
    return conversation


def get_conversations_by_user(*, session: Session, user_id: str) -> List[Conversation]:
    """
    Get all conversations for the specified user
    """
    # Validate user_id
    if not user_id or not isinstance(user_id, str):
        raise ValueError("Invalid user_id provided")

    statement = select(Conversation).where(Conversation.user_id == user_id)
    conversations = session.exec(statement).all()
    return conversations


def get_conversation_messages(*, session: Session, conversation_id: int, user_id: str) -> List[Message]:
    """
    Get all messages for a conversation, with user isolation
    """
    # Validate user_id
    if not user_id or not isinstance(user_id, str):
        raise ValueError("Invalid user_id provided")

    # Validate conversation_id
    if not conversation_id or not isinstance(conversation_id, int):
        raise ValueError("Invalid conversation_id provided")

    # Optimize query by limiting results at the database level
    statement = select(Message).where(
        Message.conversation_id == conversation_id,
        Message.user_id == user_id
    ).order_by(Message.created_at).limit(settings.MAX_CONTEXT_MESSAGES)

    messages = session.exec(statement).all()

    return messages


def get_full_conversation_history(*, session: Session, conversation_id: int, user_id: str) -> Dict[str, Any]:
    """
    Get full conversation history with metadata for context management
    """
    # Get the conversation
    conversation = get_conversation_by_id(
        session=session,
        conversation_id=conversation_id,
        user_id=user_id
    )

    if not conversation:
        return None

    # Get all messages for the conversation
    messages = get_conversation_messages(
        session=session,
        conversation_id=conversation_id,
        user_id=user_id
    )

    # Format the history with metadata
    history = {
        "conversation_id": conversation.id,
        "user_id": conversation.user_id,
        "created_at": conversation.created_at,
        "updated_at": conversation.updated_at,
        "message_count": len(messages),
        "messages": [
            {
                "id": msg.id,
                "role": msg.role,
                "content": msg.content,
                "created_at": msg.created_at
            }
            for msg in messages
        ]
    }

    return history


def trim_old_messages(*, session: Session, conversation_id: int, user_id: str) -> int:
    """
    Trim old messages in a conversation to maintain token limits
    Returns the number of messages deleted
    """
    # Get all messages for the conversation
    statement = select(Message).where(
        Message.conversation_id == conversation_id,
        Message.user_id == user_id
    ).order_by(Message.created_at)

    all_messages = session.exec(statement).all()

    # If we have more messages than the limit, remove the oldest ones
    if len(all_messages) > settings.MAX_CONTEXT_MESSAGES:
        messages_to_delete = all_messages[:-settings.MAX_CONTEXT_MESSAGES]
        for message in messages_to_delete:
            session.delete(message)
        session.commit()
        return len(messages_to_delete)

    return 0


def add_message_to_conversation(
    *,
    session: Session,
    conversation_id: int,
    user_id: str,
    role: str,
    content: str
) -> Message:
    """
    Add a message to a conversation
    """
    # Validate user_id
    if not user_id or not isinstance(user_id, str):
        raise validation_error("Invalid user_id provided")

    # Validate conversation_id
    if not conversation_id or not isinstance(conversation_id, int):
        raise validation_error("Invalid conversation_id provided")

    # Validate role
    if role not in ["user", "assistant"]:
        raise validation_error("Role must be either 'user' or 'assistant'")

    # Verify conversation belongs to user
    conversation = get_conversation_by_id(session=session, conversation_id=conversation_id, user_id=user_id)
    if not conversation:
        raise validation_error("Conversation not found or does not belong to user")

    # Create the message
    message = Message(
        conversation_id=conversation_id,
        user_id=user_id,
        role=role,
        content=content
    )

    session.add(message)
    session.commit()
    session.refresh(message)

    return message