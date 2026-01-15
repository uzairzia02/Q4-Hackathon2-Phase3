from fastapi import APIRouter, Depends, HTTPException, status, Request
from pydantic import BaseModel
from sqlmodel import Session
from typing import List, Optional
from db import get_session
from models import Task, TaskCreate, TaskUpdate
from services.task_service import (
    create_task, get_tasks, get_task_by_id, update_task,
    delete_task, toggle_task_completion
)
from middleware.auth import JWTBearer, verify_user_id_match
from utils.errors import TaskNotFoundError, ForbiddenError


class TaskCompletionRequest(BaseModel):
    completed: bool

router = APIRouter(
    prefix="/api/{user_id}/tasks",
    tags=["tasks"],
    dependencies=[Depends(JWTBearer())]
)


@router.get("/", response_model=List[Task])
def list_tasks(
    request: Request,
    user_id: str,
    session: Session = Depends(get_session),
    status: Optional[str] = None,
    sort: Optional[str] = None
):
    """
    Get all tasks for a user with optional filtering and sorting.
    """
    # Verify that the user_id in the token matches the user_id in the URL
    if not verify_user_id_match(request.state.user_id, user_id):
        raise ForbiddenError()

    return get_tasks(session=session, user_id=user_id, status=status, sort=sort)


@router.post("/", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_new_task(
    request: Request,
    user_id: str,
    task_in: TaskCreate,
    session: Session = Depends(get_session)
):
    """
    Create a new task for a user.
    """
    # Verify that the user_id in the token matches the user_id in the URL
    if not verify_user_id_match(request.state.user_id, user_id):
        raise ForbiddenError()

    return create_task(session=session, task_in=task_in, user_id=user_id)


@router.get("/{task_id}", response_model=Task)
def get_single_task(
    request: Request,
    user_id: str,
    task_id: int,
    session: Session = Depends(get_session)
):
    """
    Get a specific task by ID.
    """
    # Verify that the user_id in the token matches the user_id in the URL
    if not verify_user_id_match(request.state.user_id, user_id):
        raise ForbiddenError()

    return get_task_by_id(session=session, task_id=task_id, user_id=user_id)


@router.put("/{task_id}", response_model=Task)
def update_existing_task(
    request: Request,
    user_id: str,
    task_id: int,
    task_in: TaskUpdate,
    session: Session = Depends(get_session)
):
    """
    Update a specific task by ID.
    """
    # Verify that the user_id in the token matches the user_id in the URL
    if not verify_user_id_match(request.state.user_id, user_id):
        raise ForbiddenError()

    return update_task(session=session, task_id=task_id, task_in=task_in, user_id=user_id)


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_existing_task(
    request: Request,
    user_id: str,
    task_id: int,
    session: Session = Depends(get_session)
):
    """
    Delete a specific task by ID.
    """
    # Verify that the user_id in the token matches the user_id in the URL
    if not verify_user_id_match(request.state.user_id, user_id):
        raise ForbiddenError()

    success = delete_task(session=session, task_id=task_id, user_id=user_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )


@router.patch("/{task_id}/complete", response_model=Task)
def toggle_completion_status(
    request: Request,
    user_id: str,
    task_id: int,
    task_completion_request: TaskCompletionRequest,
    session: Session = Depends(get_session)
):
    """
    Toggle the completion status of a task.
    """
    # Verify that the user_id in the token matches the user_id in the URL
    if not verify_user_id_match(request.state.user_id, user_id):
        raise ForbiddenError()

    return toggle_task_completion(session=session, task_id=task_id, user_id=user_id, completed=task_completion_request.completed)