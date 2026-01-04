"""
Test cases for GET /api/{user_id}/tasks endpoint

Tests for:
- T035: Test GET /api/{user_id}/tasks with valid JWT returns only user's tasks
- T036: Test GET /api/{user_id}/tasks with status filter returns filtered tasks
- T037: Test GET /api/{user_id}/tasks without JWT returns 401 Unauthorized
- T038: Test user isolation: one user accessing another's tasks returns 403 Forbidden
"""

import pytest
from fastapi.testclient import TestClient
from backend.main import app
from backend.models import User, Task
from backend.auth import create_access_token
from sqlmodel import Session, create_engine, SQLModel
from backend.db import get_session
from unittest.mock import Depends
from backend.middleware.auth import JWTBearer

# Create a test client
client = TestClient(app)

# Create an in-memory database for testing
engine = create_engine("sqlite:///:memory:", echo=True)

def override_get_session():
    with Session(engine) as session:
        yield session

# Override the dependency
app.dependency_overrides[get_session] = override_get_session

# Mock the JWT authentication for testing
def mock_jwt_bearer():
    pass

# Create the database tables
SQLModel.metadata.create_all(engine)

def test_get_tasks_with_valid_jwt_returns_only_user_tasks():
    """
    T035: Test GET /api/{user_id}/tasks with valid JWT returns only user's tasks
    """
    # Create test users and tasks
    user1 = User(email="user1@example.com", name="User 1")
    user2 = User(email="user2@example.com", name="User 2")
    
    # Add users to the database
    session = next(override_get_session())
    session.add(user1)
    session.add(user2)
    session.commit()
    session.refresh(user1)
    session.refresh(user2)
    
    # Create tasks for user1
    task1 = Task(title="User 1 Task 1", user_id=user1.id)
    task2 = Task(title="User 1 Task 2", user_id=user1.id, completed=True)
    session.add(task1)
    session.add(task2)
    session.commit()
    
    # Create tasks for user2
    task3 = Task(title="User 2 Task 1", user_id=user2.id)
    session.add(task3)
    session.commit()
    
    # Create JWT token for user1
    token_data = {"sub": user1.id}
    token = create_access_token(data=token_data)
    
    # Make request to get user1's tasks
    response = client.get(
        f"/api/{user1.id}/tasks",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == 200
    data = response.json()
    
    # Verify that only user1's tasks are returned
    assert len(data) == 2
    for task in data:
        assert task["user_id"] == user1.id


def test_get_tasks_with_status_filter():
    """
    T036: Test GET /api/{user_id}/tasks with status filter returns filtered tasks
    """
    # Create JWT token for user1
    user1 = User(email="user1@example.com", name="User 1")
    session = next(override_get_session())
    session.add(user1)
    session.commit()
    session.refresh(user1)
    
    token_data = {"sub": user1.id}
    token = create_access_token(data=token_data)
    
    # Create tasks for user1
    task1 = Task(title="Pending Task", user_id=user1.id, completed=False)
    task2 = Task(title="Completed Task", user_id=user1.id, completed=True)
    session.add(task1)
    session.add(task2)
    session.commit()
    
    # Test pending filter
    response = client.get(
        f"/api/{user1.id}/tasks?status=pending",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["completed"] is False
    
    # Test completed filter
    response = client.get(
        f"/api/{user1.id}/tasks?status=completed",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["completed"] is True


def test_get_tasks_without_jwt():
    """
    T037: Test GET /api/{user_id}/tasks without JWT returns 401 Unauthorized
    """
    user1 = User(email="user1@example.com", name="User 1")
    session = next(override_get_session())
    session.add(user1)
    session.commit()
    session.refresh(user1)
    
    # Make request without JWT
    response = client.get(f"/api/{user1.id}/tasks")
    
    assert response.status_code == 401


def test_user_isolation():
    """
    T038: Test user isolation: one user accessing another's tasks returns 403 Forbidden
    """
    # Create two users
    user1 = User(email="user1@example.com", name="User 1")
    user2 = User(email="user2@example.com", name="User 2")
    session = next(override_get_session())
    session.add(user1)
    session.add(user2)
    session.commit()
    session.refresh(user1)
    session.refresh(user2)
    
    # Create task for user2
    task = Task(title="User 2 Task", user_id=user2.id)
    session.add(task)
    session.commit()
    
    # Create JWT token for user1
    token_data = {"sub": user1.id}
    token = create_access_token(data=token_data)
    
    # Try to access user2's tasks with user1's token
    response = client.get(
        f"/api/{user2.id}/tasks",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == 403