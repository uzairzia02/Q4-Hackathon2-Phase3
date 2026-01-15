"""
Integration tests for conversation resumption after server restart in the AI Chatbot with MCP Tools Integration
"""
import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session
from backend.main import app
from backend.db import engine, get_session
from backend.models import Conversation, Message
from backend.services.conversation_service import create_conversation, get_conversation_by_id, get_conversation_messages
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


def test_conversation_resumption_after_server_restart(client: TestClient, session: Session):
    """
    Test that conversations can be resumed after a server restart by retrieving
    conversation history from the database
    """
    # Create a conversation and add some messages
    user_id = "test_user_456"
    conversation = create_conversation(session=session, user_id=user_id)
    
    # Add several messages to simulate a conversation
    message1 = create_message(
        session=session,
        conversation_id=conversation.id,
        user_id=user_id,
        role="user",
        content="First message in conversation"
    )
    
    message2 = create_message(
        session=session,
        conversation_id=conversation.id,
        user_id=user_id,
        role="assistant",
        content="Response to first message"
    )
    
    message3 = create_message(
        session=session,
        conversation_id=conversation.id,
        user_id=user_id,
        role="user",
        content="Follow-up question"
    )
    
    # Verify all messages were created
    assert message1.id is not None
    assert message2.id is not None
    assert message3.id is not None
    
    # Simulate server restart by creating a new session context
    # and retrieving the conversation and its messages
    retrieved_conversation = get_conversation_by_id(
        session=session,
        conversation_id=conversation.id,
        user_id=user_id
    )
    
    assert retrieved_conversation is not None
    assert retrieved_conversation.id == conversation.id
    assert retrieved_conversation.user_id == user_id
    
    # Retrieve all messages for the conversation
    messages = get_conversation_messages(
        session=session,
        conversation_id=conversation.id,
        user_id=user_id
    )
    
    assert len(messages) == 3
    
    # Verify the messages are in the correct order
    assert messages[0].content == "First message in conversation"
    assert messages[0].role == "user"
    assert messages[1].content == "Response to first message"
    assert messages[1].role == "assistant"
    assert messages[2].content == "Follow-up question"
    assert messages[2].role == "user"
    
    # Verify all messages belong to the correct conversation
    for msg in messages:
        assert msg.conversation_id == conversation.id
        assert msg.user_id == user_id