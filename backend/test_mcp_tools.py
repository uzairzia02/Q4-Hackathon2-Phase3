"""
Test script for MCP tools to verify functionality and error handling
"""
from sqlmodel import create_engine, Session
from mcp.tools import add_task, list_tasks, complete_task, delete_task, update_task_tool
from models import User, Task
from sqlmodel import SQLModel
from typing import Dict, Any
import tempfile
import os


def test_mcp_tools():
    """
    Test the MCP tools for proper functionality and error handling
    """
    # Create an in-memory SQLite database for testing
    temp_db = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
    temp_db.close()

    try:
        # Create database engine
        engine = create_engine(f"sqlite:///{temp_db.name}")

        # Create tables
        SQLModel.metadata.create_all(engine)

        # Create a session
        with Session(engine) as session:
            # Create a test user
            test_user = User(
                email="test@example.com",
                name="Test User",
                hashed_password="fake_hashed_password"
            )
            session.add(test_user)
            session.commit()
            session.refresh(test_user)

            user_id = test_user.id

            print("Testing MCP tools...")

            # Test 1: Add a task
            print("\n1. Testing add_task...")
            try:
                result = add_task(session, user_id, "Test Task", "Test Description")
                print(f"   ✓ Add task successful: {result}")
                task_id = result["task_id"]
            except Exception as e:
                print(f"   ✗ Add task failed: {e}")

            # Test 2: List tasks
            print("\n2. Testing list_tasks...")
            try:
                result = list_tasks(session, user_id)
                print(f"   ✓ List tasks successful: {result}")
            except Exception as e:
                print(f"   ✗ List tasks failed: {e}")

            # Test 3: Update task
            print("\n3. Testing update_task_tool...")
            try:
                result = update_task_tool(session, user_id, task_id, "Updated Test Task", "Updated Description")
                print(f"   ✓ Update task successful: {result}")
            except Exception as e:
                print(f"   ✗ Update task failed: {e}")

            # Test 4: Complete task
            print("\n4. Testing complete_task...")
            try:
                result = complete_task(session, user_id, task_id)
                print(f"   ✓ Complete task successful: {result}")
            except Exception as e:
                print(f"   ✗ Complete task failed: {e}")

            # Test 5: Delete task
            print("\n5. Testing delete_task...")
            try:
                result = delete_task(session, user_id, task_id)
                print(f"   ✓ Delete task successful: {result}")
            except Exception as e:
                print(f"   ✗ Delete task failed: {e}")

            # Test 6: Error handling - invalid user_id
            print("\n6. Testing error handling with invalid user_id...")
            try:
                result = add_task(session, "invalid_user_id", "Test Task", "Test Description")
                print(f"   ✗ Should have failed but got: {result}")
            except Exception as e:
                print(f"   ✓ Correctly caught error: {e}")

            # Test 7: Error handling - invalid task_id
            print("\n7. Testing error handling with invalid task_id...")
            try:
                result = complete_task(session, user_id, 999999)
                print(f"   ✗ Should have failed but got: {result}")
            except Exception as e:
                print(f"   ✓ Correctly caught error: {e}")

            print("\n✓ All tests completed!")

    finally:
        # Clean up the temporary database file
        os.unlink(temp_db.name)


if __name__ == "__main__":
    test_mcp_tools()