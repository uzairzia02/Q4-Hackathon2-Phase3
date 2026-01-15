"""
Integration tests for complex natural language requests requiring multiple operations
"""
import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session
from backend.main import app
from backend.db import engine, get_session
from backend.models import Task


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


def test_complex_natural_language_request_integration(client: TestClient, session: Session):
    """
    Test that complex natural language requests requiring multiple operations work correctly
    """
    user_id = "test_user_999"
    
    # Test a complex request that requires multiple operations:
    # "Add a task to buy groceries, then list all my tasks"
    
    # First, add a task
    response1 = client.post(
        f"/api/{user_id}/chat",
        json={"message": "Add a task to buy groceries"},
        headers={"Authorization": "Bearer test_token"}
    )
    
    # The response should contain tool calls for add_task
    assert response1.status_code == 200
    data1 = response1.json()
    assert "tool_calls" in data1
    assert len(data1["tool_calls"]) > 0
    assert data1["tool_calls"][0]["name"] == "add_task"
    
    # Now, list tasks
    response2 = client.post(
        f"/api/{user_id}/chat",
        json={"message": "List all my tasks"},
        headers={"Authorization": "Bearer test_token"}
    )
    
    assert response2.status_code == 200
    data2 = response2.json()
    assert "tool_calls" in data2
    assert len(data2["tool_calls"]) > 0
    assert data2["tool_calls"][0]["name"] == "list_tasks"
    # Should have at least one task (the one we just added)
    assert len(data2["tool_calls"][0]["result"]) >= 1


def test_tool_chaining_integration(client: TestClient, session: Session):
    """
    Test that the AI can chain tools together based on natural language
    """
    user_id = "test_user_888"
    
    # Add a task first
    response1 = client.post(
        f"/api/{user_id}/chat",
        json={"message": "Create a task: Complete the project documentation"},
        headers={"Authorization": "Bearer test_token"}
    )
    
    assert response1.status_code == 200
    data1 = response1.json()
    assert "tool_calls" in data1
    assert any(tc["name"] == "add_task" for tc in data1["tool_calls"])
    
    # Now try to complete that task with a complex request
    response2 = client.post(
        f"/api/{user_id}/chat",
        json={"message": "Mark the project documentation task as completed"},
        headers={"Authorization": "Bearer test_token"}
    )
    
    assert response2.status_code == 200
    data2 = response2.json()
    assert "tool_calls" in data2
    # This should involve listing tasks first, then completing the specific one
    tool_names = [tc["name"] for tc in data2["tool_calls"]]
    assert "complete_task" in tool_names


def test_ambiguous_request_handling(client: TestClient, session: Session):
    """
    Test that ambiguous requests are handled properly
    """
    user_id = "test_user_777"
    
    # Add a few tasks first
    client.post(
        f"/api/{user_id}/chat",
        json={"message": "Add a task: Buy milk"},
        headers={"Authorization": "Bearer test_token"}
    )
    
    client.post(
        f"/api/{user_id}/chat",
        json={"message": "Add a task: Buy bread"},
        headers={"Authorization": "Bearer test_token"}
    )
    
    # Now try to delete with an ambiguous request
    response = client.post(
        f"/api/{user_id}/chat",
        json={"message": "Delete the first task"},
        headers={"Authorization": "Bearer test_token"}
    )
    
    assert response.status_code == 200
    data = response.json()
    # The response should either handle the ambiguity or ask for clarification
    # (depending on how the agent is configured to handle ambiguous requests)
    assert "response" in data