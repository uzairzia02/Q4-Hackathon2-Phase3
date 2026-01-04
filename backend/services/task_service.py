from sqlmodel import Session, select
from typing import List, Optional
from backend.models import Task, TaskCreate, TaskUpdate, User
from backend.utils.errors import TaskNotFoundError, UserNotFoundError, ForbiddenError, ValidationError
from datetime import datetime


def create_task(*, session: Session, task_in: TaskCreate, user_id: str) -> Task:
    """
    Create a new task for a user.

    Args:
        session: Database session
        task_in: Task creation data
        user_id: ID of the user creating the task

    Returns:
        Task: The created task
    """
    # Verify the user exists
    user = session.get(User, user_id)
    if not user:
        raise UserNotFoundError(user_id)

    # Validate input data
    if not task_in.title or len(task_in.title.strip()) == 0:
        raise ValidationError("Task title is required")

    if len(task_in.title) > 200:
        raise ValidationError("Task title must be 200 characters or less")

    if task_in.description and len(task_in.description) > 1000:
        raise ValidationError("Task description must be 1000 characters or less")

    # Create the task
    task_data = task_in.model_dump()
    task_data['user_id'] = user_id
    task = Task.model_validate(task_data)

    session.add(task)
    session.commit()
    session.refresh(task)

    return task


def get_tasks(*, session: Session, user_id: str, status: Optional[str] = None, sort: Optional[str] = None) -> List[Task]:
    """
    Get all tasks for a user with optional filtering and sorting.

    Args:
        session: Database session
        user_id: ID of the user whose tasks to retrieve
        status: Optional status filter (all, pending, completed)
        sort: Optional sort criteria (created, title)

    Returns:
        List[Task]: List of tasks for the user
    """
    # Build the query
    query = select(Task).where(Task.user_id == user_id).where(Task.deleted == False)

    # Apply status filter if specified
    if status and status != "all":
        if status == "pending":
            query = query.where(Task.completed == False)
        elif status == "completed":
            query = query.where(Task.completed == True)

    # Apply sorting if specified
    if sort == "title":
        query = query.order_by(Task.title)
    elif sort == "created":
        query = query.order_by(Task.created_at.desc())
    else:
        # Default sorting by creation date (newest first)
        query = query.order_by(Task.created_at.desc())

    # Execute the query
    tasks = session.exec(query).all()

    return tasks


def get_task_by_id(*, session: Session, task_id: int, user_id: str) -> Task:
    """
    Get a specific task by ID for a user.
    
    Args:
        session: Database session
        task_id: ID of the task to retrieve
        user_id: ID of the user requesting the task
        
    Returns:
        Task: The requested task
        
    Raises:
        TaskNotFoundError: If the task doesn't exist or doesn't belong to the user
    """
    task = session.get(Task, task_id)
    if not task:
        raise TaskNotFoundError(task_id)
    
    # Verify the task belongs to the user
    if task.user_id != user_id:
        raise ForbiddenError()
    
    return task


def update_task(*, session: Session, task_id: int, task_in: TaskUpdate, user_id: str) -> Task:
    """
    Update a task for a user.

    Args:
        session: Database session
        task_id: ID of the task to update
        task_in: Task update data
        user_id: ID of the user updating the task

    Returns:
        Task: The updated task

    Raises:
        TaskNotFoundError: If the task doesn't exist or doesn't belong to the user
    """
    task = session.get(Task, task_id)
    if not task:
        raise TaskNotFoundError(task_id)

    # Verify the task belongs to the user
    if task.user_id != user_id:
        raise ForbiddenError()

    # Validate input data if title is being updated
    if task_in.title is not None:
        if len(task_in.title) == 0:
            raise ValidationError("Task title cannot be empty")
        if len(task_in.title) > 200:
            raise ValidationError("Task title must be 200 characters or less")

    if task_in.description is not None and len(task_in.description) > 1000:
        raise ValidationError("Task description must be 1000 characters or less")

    # Update the task with the provided data
    update_data = task_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(task, field, value)

    # Update the timestamp
    task.updated_at = datetime.utcnow()

    session.add(task)
    session.commit()
    session.refresh(task)

    return task


def delete_task(*, session: Session, task_id: int, user_id: str) -> bool:
    """
    Delete a task for a user (soft delete by setting deleted flag).

    Args:
        session: Database session
        task_id: ID of the task to delete
        user_id: ID of the user deleting the task

    Returns:
        bool: True if the task was deleted, False otherwise

    Raises:
        TaskNotFoundError: If the task doesn't exist or doesn't belong to the user
    """
    task = session.get(Task, task_id)
    if not task:
        raise TaskNotFoundError(task_id)

    # Verify the task belongs to the user
    if task.user_id != user_id:
        raise ForbiddenError()

    # Implement soft delete by setting the deleted flag
    task.deleted = True
    task.updated_at = datetime.utcnow()

    session.add(task)
    session.commit()

    return True


def toggle_task_completion(*, session: Session, task_id: int, user_id: str, completed: bool) -> Task:
    """
    Toggle the completion status of a task.

    Args:
        session: Database session
        task_id: ID of the task to update
        user_id: ID of the user updating the task
        completed: New completion status

    Returns:
        Task: The updated task

    Raises:
        TaskNotFoundError: If the task doesn't exist or doesn't belong to the user
    """
    task = session.get(Task, task_id)
    if not task:
        raise TaskNotFoundError(task_id)

    # Verify the task belongs to the user
    if task.user_id != user_id:
        raise ForbiddenError()

    # Update the completion status
    task.completed = completed
    task.updated_at = datetime.utcnow()

    # Set completed_at timestamp if task is being marked as completed
    if completed:
        task.completed_at = datetime.utcnow()
    else:
        # Clear completed_at if task is being marked as incomplete
        task.completed_at = None

    session.add(task)
    session.commit()
    session.refresh(task)

    return task