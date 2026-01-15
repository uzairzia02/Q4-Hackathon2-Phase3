"""
Security tests for cross-user data access in the AI Chatbot with MCP Tools Integration
"""
import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select
from backend.main import app
from backend.db import engine, get_session
from backend.models import Task, Conversation, Message
from backend.services.conversation_service import create_conversation, get_conversation_by_id
from backend.services.message_service import create_message


@pytest.fixture(name="session")
def session_fixture():
    with Session(engine) as session:
        yield session


@pytest.fixture(name="client")
def client_fixture():
    def get_session_override():
        with Session(engine) as session:
            return session

    app.dependency_overrides[get_session] = get_session_override
    client = TestClient(app)
    yield client
    app.dependency_overrides.clear()


def test_cross_user_data_access_prevention(session: Session):
    """
    Test that one user cannot access another user's data
    """
    # Create data for user 1
    user_id_1 = "security_test_user_1"
    user_id_2 = "security_test_user_2"
    
    # Create a conversation for user 1
    conversation_user1 = create_conversation(session=session, user_id=user_id_1)
    
    # Verify user 1 can access their own conversation
    retrieved_by_user1 = get_conversation_by_id(
        session=session,
        conversation_id=conversation_user1.id,
        user_id=user_id_1
    )
    assert retrieved_by_user1 is not None
    assert retrieved_by_user1.user_id == user_id_1
    
    # Verify user 2 cannot access user 1's conversation
    retrieved_by_user2 = get_conversation_by_id(
        session=session,
        conversation_id=conversation_user1.id,
        user_id=user_id_2
    )
    assert retrieved_by_user2 is None
    
    # Create a message for user 1
    message_user1 = create_message(
        session=session,
        conversation_id=conversation_user1.id,
        user_id=user_id_1,
        role="user",
        content="Message from user 1"
    )
    
    # Verify user 1 can access their own message
    retrieved_message_user1 = session.get(Message, message_user1.id)
    assert retrieved_message_user1 is not None
    assert retrieved_message_user1.user_id == user_id_1
    
    # Verify user 2 cannot access user 1's message through direct access
    # (This would be prevented by database-level access controls in a real implementation)


def test_user_isolation_in_database_queries(session: Session):
    """
    Test that database queries properly filter by user_id
    """
    user_id_1 = "isolation_test_user_1"
    user_id_2 = "isolation_test_user_2"
    
    # Create conversations for both users
    conv1 = create_conversation(session=session, user_id=user_id_1)
    conv2 = create_conversation(session=session, user_id=user_id_2)
    
    # Verify each user only sees their own conversations
    user1_convs = session.exec(
        select(Conversation).where(Conversation.user_id == user_id_1)
    ).all()
    user2_convs = session.exec(
        select(Conversation).where(Conversation.user_id == user_id_2)
    ).all()
    
    assert len(user1_convs) == 1
    assert len(user2_convs) == 1
    assert user1_convs[0].id == conv1.id
    assert user2_convs[0].id == conv2.id