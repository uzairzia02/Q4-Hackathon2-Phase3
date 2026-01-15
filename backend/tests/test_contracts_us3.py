"""
Contract tests for tool chaining operations in the AI Chatbot with MCP Tools Integration
"""
import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session
from backend.main import app
from backend.db import engine, get_session
from backend.mcp_server import mcp_server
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


def test_tool_chaining_contract(session: Session):
    """
    Test that tools can be chained together properly
    """
    user_id = "test_user_789"
    
    # Add a task first
    add_task_result = mcp_server.execute_tool(
        session=session,
        tool_name="add_task",
        user_id=user_id,
        title="Test task for chaining",
        description="This task is for testing tool chaining"
    )
    
    assert add_task_result["title"] == "Test task for chaining"
    task_id = add_task_result["id"]
    
    # List tasks to verify the task was added
    list_tasks_result = mcp_server.execute_tool(
        session=session,
        tool_name="list_tasks",
        user_id=user_id
    )
    
    assert len(list_tasks_result) == 1
    assert list_tasks_result[0]["id"] == task_id
    
    # Complete the task
    complete_task_result = mcp_server.execute_tool(
        session=session,
        tool_name="complete_task",
        user_id=user_id,
        task_id=task_id
    )
    
    assert complete_task_result["completed"] is True
    
    # Verify the task is now completed by listing again
    list_tasks_result = mcp_server.execute_tool(
        session=session,
        tool_name="list_tasks",
        user_id=user_id,
        status="completed"
    )
    
    assert len(list_tasks_result) == 1
    assert list_tasks_result[0]["id"] == task_id
    assert list_tasks_result[0]["completed"] is True


def test_tool_parameters_validation(session: Session):
    """
    Test that tools properly validate their parameters
    """
    user_id = "test_user_789"
    
    # Test that add_task requires title
    with pytest.raises(TypeError):
        mcp_server.execute_tool(
            session=session,
            tool_name="add_task",
            user_id=user_id
            # Missing required title parameter
        )
    
    # Test that complete_task requires task_id
    with pytest.raises(TypeError):
        mcp_server.execute_tool(
            session=session,
            tool_name="complete_task",
            user_id=user_id
            # Missing required task_id parameter
        )