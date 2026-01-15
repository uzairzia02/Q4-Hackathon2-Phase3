"""
Authentication endpoints for the hackathon-todo application.

This module implements user registration, login, and JWT token verification endpoints.
"""

from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlmodel import SQLModel, Session
from db import get_session
from models import User
from auth import verify_password, get_password_hash, create_access_token
from utils.rate_limiter import rate_limit
from datetime import timedelta
from typing import Optional
import uuid

router = APIRouter(prefix="/api/auth", tags=["auth"])

class UserRegistration(SQLModel):
    email: str
    password: str
    name: Optional[str] = None


class UserLogin(SQLModel):
    email: str
    password: str


class TokenResponse(SQLModel):
    access_token: str
    token_type: str


@router.post("/register", response_model=User)
def register(user_data: UserRegistration, session: Session = Depends(get_session)):
    """
    Register a new user.
    """
    # Check if user already exists
    existing_user = session.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    # Create new user with hashed password
    hashed_password = get_password_hash(user_data.password)
    user = User(
        id=str(uuid.uuid4()),
        email=user_data.email,
        name=user_data.name,
        hashed_password=hashed_password
    )

    session.add(user)
    session.commit()
    session.refresh(user)

    return user


@router.post("/login", response_model=TokenResponse)
def login(request: Request, user_data: UserLogin, session: Session = Depends(get_session)):
    """
    Login a user and return JWT token.
    """
    try:
        # Find user by email
        user = session.query(User).filter(User.email == user_data.email).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )

        # Verify the password
        print(f"Verifying password for user: {user.email}")
        password_verified = verify_password(user_data.password, user.hashed_password)
        print(f"Password verification result: {password_verified}")

        if not password_verified:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )

        # Create access token
        access_token_expires = timedelta(minutes=60 * 24 * 7)  # 7 days
        access_token = create_access_token(
            data={"sub": user.id}, expires_delta=access_token_expires
        )

        print(f"Login successful for user: {user.email}")
        return {"access_token": access_token, "token_type": "bearer"}
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        # Log the error for debugging
        print(f"Error during login: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred during login"
        )