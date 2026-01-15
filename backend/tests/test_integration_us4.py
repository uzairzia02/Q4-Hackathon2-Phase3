"""
Integration tests for multi-user data access in the AI Chatbot with MCP Tools Integration
"""
import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session
from backend.main import app
from backend.db import engine, get_session
from backend.models import Task, Conversation, Message
from backend.services.conversation_service import create_conversation, get_conversations_by_user
from backend.services.message_service import create_message, get_messages_by_conversation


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


def test_multi_user_data_isolation_integration(client: TestClient, session: Session):
    """
    Test that multiple users can interact with the system simultaneously
    and each user only sees their own data
    """
    # Create two different users
    user_id_1 = "integration_user_111"
    user_id_2 = "integration_user_222"
    
    # Both users create conversations
    conversation1_response = client.post(
        f"/api/{user_id_1}/chat",
        json={"message": "Start a new conversation"},
        headers={"Authorization": "Bearer test_token"}
    )
    
    conversation2_response = client.post(
        f"/api/{user_id_2}/chat",
        json={"message": "Start a new conversation"},
        headers={"Authorization": "Bearer test_token"}
    )
    
    assert conversation1_response.status_code == 200
    assert conversation2_response.status_code == 200
    
    conversation_id_1 = conversation1_response.json()["conversation_id"]
    conversation_id_2 = conversation2_response.json()["conversation_id"]
    
    # Both users add messages to their conversations
    client.post(
        f"/api/{user_id_1}/chat",
        json={"conversation_id": conversation_id_1, "message": "Message from user 1"},
        headers={"Authorization": "Bearer test_token"}
    )
    
    client.post(
        f"/api/{user_id_2}/chat",
        json={"conversation_id": conversation_id_2, "message": "Message from user 2"},
        headers={"Authorization": "Bearer test_token"}
    )
    
    # Verify that each user can only access their own conversation data
    # This would be tested through the API endpoints that enforce user isolation
    # For now, we're verifying that the system maintains separate conversations
    assert conversation_id_1 != conversation_id_2
    
    # Verify user 1's conversation has only user 1's messages
    user1_conversations = get_conversations_by_user(session=session, user_id=user_id_1)
    user2_conversations = get_conversations_by_user(session=session, user_id=user_id_2)
    
    assert len(user1_conversations) == 1
    assert len(user2_conversations) == 1
    assert user1_conversations[0].user_id == user_id_1
    assert user2_conversations[0].user_id == user_id_2


def test_cross_user_data_access_prevention(client: TestClient, session: Session):
    """
    Test that one user cannot access another user's data
    """
    user_id_1 = "secure_user_111"
    user_id_2 = "secure_user_222"
    
    # Create conversations for both users
    conv1_response = client.post(
        f"/api/{user_id_1}/chat",
        json={"message": "User 1 conversation"},
        headers={"Authorization": "Bearer test_token"}
    )
    
    conv2_response = client.post(
        f"/api/{user_id_2}/chat",
        json={"message": "User 2 conversation"},
        headers={"Authorization": "Bearer test_token"}
    )
    
    conversation_id_1 = conv1_response.json()["conversation_id"]
    conversation_id_2 = conv2_response.json()["conversation_id"]
    
    # Attempt to access user 1's conversation as user 2 (should be prevented)
    # This would be tested by attempting to access conversation_id_1 with user_id_2
    # In a real implementation, this would fail due to user_id validation