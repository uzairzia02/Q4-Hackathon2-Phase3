"""
Contract tests for conversation persistence in the AI Chatbot with MCP Tools Integration
"""
import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session
from backend.main import app
from backend.db import engine, get_session
from backend.models import Conversation, Message
from backend.services.conversation_service import create_conversation, add_message_to_conversation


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


def test_conversation_persistence_contract(client: TestClient, session: Session):
    """
    Test that conversations and messages are properly persisted in the database
    """
    # Create a conversation
    user_id = "test_user_123"
    conversation = create_conversation(session=session, user_id=user_id)
    
    # Add a message to the conversation
    message_content = "Test message for persistence"
    message = add_message_to_conversation(
        session=session,
        conversation_id=conversation.id,
        user_id=user_id,
        role="user",
        content=message_content
    )
    
    # Verify the conversation and message exist in the database
    assert conversation.id is not None
    assert message.id is not None
    assert message.content == message_content
    assert message.conversation_id == conversation.id
    assert message.user_id == user_id
    
    # Verify we can retrieve the conversation and its messages
    retrieved_conversation = session.get(Conversation, conversation.id)
    assert retrieved_conversation is not None
    assert retrieved_conversation.user_id == user_id
    
    # Verify we can retrieve the message
    retrieved_message = session.get(Message, message.id)
    assert retrieved_message is not None
    assert retrieved_message.content == message_content
    assert retrieved_message.conversation_id == conversation.id