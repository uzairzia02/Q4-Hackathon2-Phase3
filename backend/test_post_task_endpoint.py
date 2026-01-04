"""
Test cases for POST /api/{user_id}/tasks endpoint

Tests for:
- T025: Test POST /api/{user_id}/tasks with valid JWT creates task for authenticated user
- T026: Test POST /api/{user_id}/tasks without JWT returns 401 Unauthorized
- T027: Test POST /api/{user_id}/tasks with invalid JWT returns 401 Unauthorized
"""

import pytest
from fastapi.testclient import TestClient
from backend.main import app
from backend.models import User, Task
from backend.auth import create_access_token
from sqlmodel import Session, create_engine, SQLModel
from backend.db import get_session
from datetime import timedelta
import uuid

# Create a test client
client = TestClient(app)

# Create an in-memory database for testing
engine = create_engine("sqlite:///:memory:", echo=True)

def override_get_session():
    with Session(engine) as session:
        yield session

# Override the dependency
app.dependency_overrides[get_session] = override_get_session

# Create the database tables
SQLModel.metadata.create_all(engine)

def test_post_tasks_with_valid_jwt_creates_task():
    """
    T025: Test POST /api/{user_id}/tasks with valid JWT creates task for authenticated user
    """
    # Create a user
    user = User(
        id=str(uuid.uuid4()),
        email="test@example.com",
        name="Test User"
    )
    session = next(override_get_session())
    session.add(user)
    session.commit()
    
    # Create a JWT token for the user
    token_data = {"sub": user.id}
    token = create_access_token(data=token_data)
    
    # Create a task
    task_data = {
        "title": "Test Task",
        "description": "Test Description"
    }
    
    response = client.post(
        f"/api/{user.id}/tasks",
        json=task_data,
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Task"
    assert data["description"] == "Test Description"
    assert data["user_id"] == user.id
    assert data["completed"] is False


def test_post_tasks_without_jwt():
    """
    T026: Test POST /api/{user_id}/tasks without JWT returns 401 Unauthorized
    """
    # Create a user
    user = User(
        id=str(uuid.uuid4()),
        email="test@example.com",
        name="Test User"
    )
    session = next(override_get_session())
    session.add(user)
    session.commit()
    
    # Try to create a task without JWT
    task_data = {
        "title": "Test Task",
        "description": "Test Description"
    }
    
    response = client.post(
        f"/api/{user.id}/tasks",
        json=task_data
    )
    
    assert response.status_code == 401


def test_post_tasks_with_invalid_jwt():
    """
    T027: Test POST /api/{user_id}/tasks with invalid JWT returns 401 Unauthorized
    """
    # Create a user
    user = User(
        id=str(uuid.uuid4()),
        email="test@example.com",
        name="Test User"
    )
    session = next(override_get_session())
    session.add(user)
    session.commit()
    
    # Try to create a task with an invalid JWT
    task_data = {
        "title": "Test Task",
        "description": "Test Description"
    }
    
    response = client.post(
        f"/api/{user.id}/tasks",
        json=task_data,
        headers={"Authorization": "Bearer invalid_token"}
    )
    
    assert response.status_code == 401