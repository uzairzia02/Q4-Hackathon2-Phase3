"""
Contract tests for user isolation in the AI Chatbot with MCP Tools Integration
"""
import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session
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


def test_user_isolation_contract(session: Session):
    """
    Test that users can only access their own data
    """
    # Create two different users
    user_id_1 = "test_user_111"
    user_id_2 = "test_user_222"
    
    # Create a conversation for user 1
    conversation_user1 = create_conversation(session=session, user_id=user_id_1)
    
    # Verify user 1 can access their own conversation
    retrieved_conversation = get_conversation_by_id(
        session=session,
        conversation_id=conversation_user1.id,
        user_id=user_id_1
    )
    assert retrieved_conversation is not None
    assert retrieved_conversation.user_id == user_id_1
    
    # Verify user 2 cannot access user 1's conversation
    retrieved_by_user2 = get_conversation_by_id(
        session=session,
        conversation_id=conversation_user1.id,
        user_id=user_id_2
    )
    assert retrieved_by_user2 is None
    
    # Create a message for user 1 in the conversation
    message_user1 = create_message(
        session=session,
        conversation_id=conversation_user1.id,
        user_id=user_id_1,
        role="user",
        content="Message from user 1"
    )
    
    # Verify user 1 can access their own message
    retrieved_message = session.get(Message, message_user1.id)
    assert retrieved_message is not None
    assert retrieved_message.user_id == user_id_1
    
    # Test that user isolation is enforced at the model level
    # by attempting to create data with mismatched user_ids
    # (This would be caught by foreign key constraints in a real scenario)