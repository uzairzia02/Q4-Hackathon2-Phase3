from sqlmodel import Session, select
from typing import List, Optional
from models import Message
from utils.error_handlers import validation_error


def create_message(
    *,
    session: Session,
    conversation_id: int,
    user_id: str,
    role: str,
    content: str
) -> Message:
    """
    Create a new message in a conversation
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


def get_message_by_id(*, session: Session, message_id: int, user_id: str) -> Optional[Message]:
    """
    Get a message by ID for the specified user
    """
    # Validate user_id
    if not user_id or not isinstance(user_id, str):
        raise validation_error("Invalid user_id provided")

    # Validate message_id
    if not message_id or not isinstance(message_id, int):
        raise validation_error("Invalid message_id provided")

    statement = select(Message).where(
        Message.id == message_id,
        Message.user_id == user_id
    )
    message = session.exec(statement).first()
    return message


def get_messages_by_conversation(*, session: Session, conversation_id: int, user_id: str) -> List[Message]:
    """
    Get all messages for a conversation, with user isolation
    """
    # Validate user_id
    if not user_id or not isinstance(user_id, str):
        raise validation_error("Invalid user_id provided")

    # Validate conversation_id
    if not conversation_id or not isinstance(conversation_id, int):
        raise validation_error("Invalid conversation_id provided")

    statement = select(Message).where(
        Message.conversation_id == conversation_id,
        Message.user_id == user_id
    ).order_by(Message.created_at)

    messages = session.exec(statement).all()
    return messages


def get_recent_messages_by_conversation(*, session: Session, conversation_id: int, user_id: str, limit: int = 50) -> List[Message]:
    """
    Get recent messages for a conversation with a limit, with user isolation
    """
    # Validate user_id
    if not user_id or not isinstance(user_id, str):
        raise validation_error("Invalid user_id provided")

    # Validate conversation_id
    if not conversation_id or not isinstance(conversation_id, int):
        raise validation_error("Invalid conversation_id provided")

    # Validate limit
    if not limit or not isinstance(limit, int) or limit <= 0:
        raise validation_error("Invalid limit provided")

    statement = select(Message).where(
        Message.conversation_id == conversation_id,
        Message.user_id == user_id
    ).order_by(Message.created_at.desc()).limit(limit)

    messages = session.exec(statement).all()
    # Reverse the list to maintain chronological order
    return list(reversed(messages))


def update_message_content(*, session: Session, message_id: int, content: str, user_id: str) -> Optional[Message]:
    """
    Update a message's content
    """
    # Validate user_id
    if not user_id or not isinstance(user_id, str):
        raise validation_error("Invalid user_id provided")

    # Validate message_id
    if not message_id or not isinstance(message_id, int):
        raise validation_error("Invalid message_id provided")

    # Validate content
    if not content or not isinstance(content, str):
        raise validation_error("Invalid content provided")

    message = get_message_by_id(session=session, message_id=message_id, user_id=user_id)
    if not message:
        return None

    message.content = content
    session.add(message)
    session.commit()
    session.refresh(message)

    return message


def delete_message(*, session: Session, message_id: int, user_id: str) -> bool:
    """
    Delete a message
    """
    # Validate user_id
    if not user_id or not isinstance(user_id, str):
        raise validation_error("Invalid user_id provided")

    # Validate message_id
    if not message_id or not isinstance(message_id, int):
        raise validation_error("Invalid message_id provided")

    message = get_message_by_id(session=session, message_id=message_id, user_id=user_id)
    if not message:
        return False

    session.delete(message)
    session.commit()
    return True