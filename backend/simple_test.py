#!/usr/bin/env python3
"""
Simple test script to verify MCP tools functionality
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sqlmodel import create_engine, Session
from models import User, Task, create_db_engine
from mcp.tools import add_task, list_tasks, complete_task, delete_task, update_task_tool
from config import settings
import uuid

def test_mcp_tools():
    # Create an in-memory database for testing
    engine = create_engine("sqlite:///:memory:")

    # Create tables
    from sqlmodel import SQLModel
    SQLModel.metadata.create_all(engine)

    # Create a test user
    user_id = str(uuid.uuid4())
    with Session(engine) as session:
        user = User(
            id=user_id,
            email="test@example.com",
            name="Test User",
            hashed_password="fake_hashed_password"
        )
        session.add(user)
        session.commit()

        print(f"Created test user: {user_id}")

        # Test adding a task
        print("\n--- Testing add_task ---")
        try:
            result = add_task(
                session=session,
                user_id=user_id,
                title="Go to gym tomorrow",
                description="Morning workout session"
            )
            print(f"Add task result: {result}")
            task_id = result["task_id"]
        except Exception as e:
            print(f"Error adding task: {e}")
            return

        # Test listing tasks
        print("\n--- Testing list_tasks ---")
        try:
            tasks = list_tasks(session=session, user_id=user_id)
            print(f"List tasks result: {tasks}")
        except Exception as e:
            print(f"Error listing tasks: {e}")
            return

        # Test updating a task
        print("\n--- Testing update_task_tool ---")
        try:
            update_result = update_task_tool(
                session=session,
                user_id=user_id,
                task_id=task_id,
                title="Go to gym tomorrow - Updated",
                description="Evening workout session instead"
            )
            print(f"Update task result: {update_result}")
        except Exception as e:
            print(f"Error updating task: {e}")
            return

        # Test completing a task
        print("\n--- Testing complete_task ---")
        try:
            complete_result = complete_task(
                session=session,
                user_id=user_id,
                task_id=task_id
            )
            print(f"Complete task result: {complete_result}")
        except Exception as e:
            print(f"Error completing task: {e}")
            return

        # Test listing tasks again to see completion
        print("\n--- Testing list_tasks after completion ---")
        try:
            tasks_after = list_tasks(session=session, user_id=user_id)
            print(f"List tasks after completion: {tasks_after}")
        except Exception as e:
            print(f"Error listing tasks after completion: {e}")
            return

        # Test deleting a task
        print("\n--- Testing delete_task ---")
        try:
            delete_result = delete_task(
                session=session,
                user_id=user_id,
                task_id=task_id
            )
            print(f"Delete task result: {delete_result}")
        except Exception as e:
            print(f"Error deleting task: {e}")
            return

        # Final list to confirm deletion
        print("\n--- Testing list_tasks after deletion ---")
        try:
            final_tasks = list_tasks(session=session, user_id=user_id)
            print(f"Final tasks list: {final_tasks}")
        except Exception as e:
            print(f"Error in final listing: {e}")
            return

    print("\n--- All MCP tools tests completed successfully! ---")

if __name__ == "__main__":
    test_mcp_tools()