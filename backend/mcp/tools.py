"""
MCP (Model Context Protocol) Tools for hackathon-todo Phase III AI Chatbot

This module implements MCP tools that follow the exact specification:
- Require user_id in every tool
- Stateless operation only
- Exact return format: {"task_id": int, "status": str, "title": str} or task array
- Handle errors gracefully
- Use SQLModel for database interactions
- Ready for integration with Official MCP SDK
"""

from sqlmodel import Session
from typing import List, Dict, Any, Optional
from models import Task, TaskCreate, TaskUpdate
from services.task_service import (
    create_task, get_tasks, get_task_by_id, update_task,
    delete_task, toggle_task_completion
)
from pydantic import BaseModel


class TaskCreateRequest(BaseModel):
    """Request model for creating a task"""
    user_id: str
    title: str
    description: Optional[str] = None


class TaskUpdateRequest(BaseModel):
    """Request model for updating a task"""
    user_id: str
    task_id: int
    title: Optional[str] = None
    description: Optional[str] = None


class TaskCompleteRequest(BaseModel):
    """Request model for completing a task"""
    user_id: str
    task_id: int


class TaskDeleteRequest(BaseModel):
    """Request model for deleting a task"""
    user_id: str
    task_id: int


class ListTasksRequest(BaseModel):
    """Request model for listing tasks"""
    user_id: str
    status: Optional[str] = "all"  # "all", "pending", "completed"


def add_task(session: Session, user_id: str, title: str, description: Optional[str] = None) -> Dict[str, Any]:
    """
    Creates a new task for the specified user.

    Args:
        session: Database session
        user_id: The unique identifier of the user for whom to create the task
        title: The title of the task to create
        description: An optional description for the task

    Returns:
        Dict with task information following the exact specification format
    """
    try:
        # Validate input
        if not user_id or not isinstance(user_id, str):
            raise ValueError("Invalid user_id provided")
        if not title or not isinstance(title, str) or len(title.strip()) == 0:
            raise ValueError("Task title is required")
        if len(title) > 200:
            raise ValueError("Task title must be 200 characters or less")
        if description and len(description) > 1000:
            raise ValueError("Task description must be 1000 characters or less")

        # Create task using service layer
        task_create_data = TaskCreate(title=title, description=description)
        task = create_task(session=session, task_in=task_create_data, user_id=user_id)

        # Return in the exact format specified
        return {
            "task_id": task.id,
            "status": "created" if not task.completed else "completed",
            "title": task.title
        }

    except Exception as e:
        # Handle errors gracefully
        raise e


def list_tasks(session: Session, user_id: str, status: Optional[str] = "all") -> List[Dict[str, Any]]:
    """
    Returns all tasks for the specified user, with optional filtering by status.

    Args:
        session: Database session
        user_id: The unique identifier of the user whose tasks to retrieve
        status: Filter tasks by status. Valid values are "all", "pending", or "completed".
                Defaults to "all" if not specified.

    Returns:
        List of tasks in the exact specification format
    """
    try:
        # Validate input
        if not user_id or not isinstance(user_id, str):
            raise ValueError("Invalid user_id provided")

        valid_statuses = ["all", "pending", "completed"]
        if status and status not in valid_statuses:
            raise ValueError(f"Invalid status parameter. Must be one of: {valid_statuses}")

        # Get tasks using service layer
        tasks = get_tasks(session=session, user_id=user_id, status=status)

        # Format response according to specification
        result = []
        for task in tasks:
            result.append({
                "task_id": task.id,
                "status": "completed" if task.completed else "pending",
                "title": task.title
            })

        return result

    except Exception as e:
        # Handle errors gracefully
        raise e


def complete_task(session: Session, user_id: str, task_id: int) -> Dict[str, Any]:
    """
    Marks a specific task as completed for the specified user.

    Args:
        session: Database session
        user_id: The unique identifier of the user who owns the task
        task_id: The ID of the task to mark as completed

    Returns:
        Dict with task information in the exact specification format
    """
    try:
        # Validate input
        if not user_id or not isinstance(user_id, str):
            raise ValueError("Invalid user_id provided")
        if not task_id or not isinstance(task_id, int):
            raise ValueError("Invalid task_id provided")

        # Toggle task completion using service layer
        task = toggle_task_completion(session=session, task_id=task_id, user_id=user_id, completed=True)

        # Return in the exact format specified
        return {
            "task_id": task.id,
            "status": "completed",
            "title": task.title
        }

    except Exception as e:
        # Handle errors gracefully
        raise e


def delete_task(session: Session, user_id: str, task_id: int) -> Dict[str, Any]:
    """
    Removes a specific task from the specified user's task list.

    Args:
        session: Database session
        user_id: The unique identifier of the user who owns the task
        task_id: The ID of the task to delete

    Returns:
        Dict indicating success in the specification format
    """
    try:
        # Validate input
        if not user_id or not isinstance(user_id, str):
            raise ValueError("Invalid user_id provided")
        if not task_id or not isinstance(task_id, int):
            raise ValueError("Invalid task_id provided")

        # Delete task using service layer (soft delete)
        success = delete_task(session=session, task_id=task_id, user_id=user_id)

        if not success:
            raise ValueError("Failed to delete task")

        # Return success indicator
        return {
            "task_id": task_id,
            "status": "deleted",
            "title": "Task deleted successfully"
        }

    except Exception as e:
        # Handle errors gracefully
        raise e


def update_task_tool(session: Session, user_id: str, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Dict[str, Any]:
    """
    Modifies properties of a specific task for the specified user.

    Args:
        session: Database session
        user_id: The unique identifier of the user who owns the task
        task_id: The ID of the task to update
        title: New title for the task (if provided)
        description: New description for the task (if provided)

    Returns:
        Dict with task information in the exact specification format
    """
    try:
        # Validate input
        if not user_id or not isinstance(user_id, str):
            raise ValueError("Invalid user_id provided")
        if not task_id or not isinstance(task_id, int):
            raise ValueError("Invalid task_id provided")
        if title is None and description is None:
            raise ValueError("At least one of title or description must be provided for update")

        if title and len(title.strip()) == 0:
            raise ValueError("Task title cannot be empty")
        if title and len(title) > 200:
            raise ValueError("Task title must be 200 characters or less")
        if description and len(description) > 1000:
            raise ValueError("Task description must be 1000 characters or less")

        # Prepare update data
        update_data = {"title": title, "description": description}
        task_update = TaskUpdate(title=title, description=description)

        # Update task using service layer
        task = update_task(session=session, task_id=task_id, task_in=task_update, user_id=user_id)

        # Return in the exact format specified
        return {
            "task_id": task.id,
            "status": "updated",
            "title": task.title
        }

    except Exception as e:
        # Handle errors gracefully
        raise e


# JSON Schema definitions for MCP tools
MCP_TOOLS_SCHEMA = {
    "tools": [
        {
            "type": "function",
            "function": {
                "name": "add_task",
                "description": "Add a new task for the user",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "session": {"type": "object", "description": "Database session"},
                        "user_id": {"type": "string", "description": "The user's ID"},
                        "title": {"type": "string", "description": "The title of the task"},
                        "description": {"type": "string", "description": "Optional description of the task"}
                    },
                    "required": ["session", "user_id", "title"]
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "list_tasks",
                "description": "List tasks for the user",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "session": {"type": "object", "description": "Database session"},
                        "user_id": {"type": "string", "description": "The user's ID"},
                        "status": {"type": "string", "enum": ["all", "pending", "completed"], "description": "Filter tasks by status"}
                    },
                    "required": ["session", "user_id"]
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "complete_task",
                "description": "Mark a task as completed",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "session": {"type": "object", "description": "Database session"},
                        "user_id": {"type": "string", "description": "The user's ID"},
                        "task_id": {"type": "integer", "description": "The ID of the task to complete"}
                    },
                    "required": ["session", "user_id", "task_id"]
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "delete_task",
                "description": "Delete a task",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "session": {"type": "object", "description": "Database session"},
                        "user_id": {"type": "string", "description": "The user's ID"},
                        "task_id": {"type": "integer", "description": "The ID of the task to delete"}
                    },
                    "required": ["session", "user_id", "task_id"]
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "update_task_tool",
                "description": "Update a task",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "session": {"type": "object", "description": "Database session"},
                        "user_id": {"type": "string", "description": "The user's ID"},
                        "task_id": {"type": "integer", "description": "The ID of the task to update"},
                        "title": {"type": "string", "description": "The new title of the task"},
                        "description": {"type": "string", "description": "The new description of the task"}
                    },
                    "required": ["session", "user_id", "task_id"]
                }
            }
        }
    ]
}