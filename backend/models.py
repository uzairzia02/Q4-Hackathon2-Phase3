from sqlmodel import SQLModel, Field, create_engine, Session
from typing import Optional
from datetime import datetime
import uuid


# User model (from Better Auth, but we'll define the interface we need)
class UserBase(SQLModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    email: str = Field(unique=True, nullable=False)
    name: Optional[str] = Field(default=None)


# Pydantic models for request/response validation
from pydantic import BaseModel

class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None


# User model for database
class User(UserBase, table=True):
    hashed_password: str


# Task model (existing from Phase II)
class TaskBase(SQLModel):
    title: str = Field(min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    completed: bool = Field(default=False)
    user_id: str = Field(foreign_key="user.id")


class Task(TaskBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    completed_at: Optional[datetime] = Field(default=None)
    deleted: bool = Field(default=False)


# New Conversation model for Phase III
class ConversationBase(SQLModel):
    user_id: str = Field(foreign_key="user.id")


class Conversation(ConversationBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow, index=True)
    updated_at: datetime = Field(default_factory=datetime.utcnow, index=True)


# New Message model for Phase III
class MessageBase(SQLModel):
    conversation_id: int = Field(foreign_key="conversation.id")
    user_id: str = Field(foreign_key="user.id")
    role: str = Field(regex="^(user|assistant)$")  # Either "user" or "assistant"
    content: str = Field(nullable=False)


class Message(MessageBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow, index=True)


# Create the database engine
def create_db_engine(database_url: str):
    return create_engine(database_url)