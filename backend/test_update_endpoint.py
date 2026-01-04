"""
Test cases for PUT and PATCH /api/{user_id}/tasks/{id} endpoints

Tests for:
- T048: Test PUT /api/{user_id}/tasks/{id} updates task details for owner
- T049: Test PATCH /api/{user_id}/tasks/{id}/complete toggles completion status
- T050: Test PUT /api/{user_id}/tasks/{id} for non-owner returns 403 Forbidden
- T051: Test PATCH /api/{user_id}/tasks/{id}/complete for non-owner returns 403 Forbidden
"""

import pytest
from fastapi.testclient import TestClient
from backend.main import app
from backend.models import User, Task
from backend.auth import create_access_token
from sqlmodel import Session, create_engine, SQLModel
from backend.db import get_session
from unittest.mock import Depends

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

def test_put_task_updates_details_for_owner():
    """
    T048: Test PUT /api/{user_id}/tasks/{id} updates task details for owner
    """
    # Create user and task
    user = User(email="user@example.com", name="Test User")
    session = next(override_get_session())
    session.add(user)
    session.commit()
    session.refresh(user)
    
    task = Task(title="Original Title", description="Original Description", user_id=user.id)
    session.add(task)
    session.commit()
    session.refresh(task)
    
    # Create JWT token for the user
    token_data = {"sub": user.id}
    token = create_access_token(data=token_data)
    
    # Update the task
    update_data = {
        "title": "Updated Title",
        "description": "Updated Description"
    }
    
    response = client.put(
        f"/api/{user.id}/tasks/{task.id}",
        json=update_data,
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == 200
    updated_task = response.json()
    assert updated_task["title"] == "Updated Title"
    assert updated_task["description"] == "Updated Description"


def test_patch_task_toggles_completion():
    """
    T049: Test PATCH /api/{user_id}/tasks/{id}/complete toggles completion status
    """
    # Create user and task
    user = User(email="user@example.com", name="Test User")
    session = next(override_get_session())
    session.add(user)
    session.commit()
    session.refresh(user)
    
    task = Task(title="Test Task", user_id=user.id, completed=False)
    session.add(task)
    session.commit()
    session.refresh(task)
    
    # Create JWT token for the user
    token_data = {"sub": user.id}
    token = create_access_token(data=token_data)
    
    # Toggle completion status to True
    patch_data = {"completed": True}
    
    response = client.patch(
        f"/api/{user.id}/tasks/{task.id}/complete",
        json=patch_data,
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == 200
    updated_task = response.json()
    assert updated_task["completed"] is True


def test_put_task_for_non_owner():
    """
    T050: Test PUT /api/{user_id}/tasks/{id} for non-owner returns 403 Forbidden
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
    
    # Create task for user1
    task = Task(title="User1's Task", user_id=user1.id)
    session.add(task)
    session.commit()
    session.refresh(task)
    
    # Create JWT token for user2
    token_data = {"sub": user2.id}
    token = create_access_token(data=token_data)
    
    # Try to update user1's task with user2's token
    update_data = {"title": "Hacked Title"}
    
    response = client.put(
        f"/api/{user1.id}/tasks/{task.id}",
        json=update_data,
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == 403


def test_patch_task_completion_for_non_owner():
    """
    T051: Test PATCH /api/{user_id}/tasks/{id}/complete for non-owner returns 403 Forbidden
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
    
    # Create task for user1
    task = Task(title="User1's Task", user_id=user1.id, completed=False)
    session.add(task)
    session.commit()
    session.refresh(task)
    
    # Create JWT token for user2
    token_data = {"sub": user2.id}
    token = create_access_token(data=token_data)
    
    # Try to toggle user1's task completion with user2's token
    patch_data = {"completed": True}
    
    response = client.patch(
        f"/api/{user1.id}/tasks/{task.id}/complete",
        json=patch_data,
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == 403