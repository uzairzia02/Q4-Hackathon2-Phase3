from fastapi import HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import jwt
from jwt.exceptions import InvalidTokenError
from config import settings
from typing import Optional
import uuid
import time
from datetime import timedelta, datetime
from passlib.context import CryptContext


# Password hashing context with argon2 as primary (more secure and no 72-byte password limit)
# We'll keep bcrypt for backward compatibility with existing hashed passwords
pwd_context = CryptContext(schemes=["argon2", "bcrypt"], deprecated="auto")

security = HTTPBearer()


def verify_token(token: str) -> Optional[dict]:
    """
    Verify the JWT token and return the payload if valid
    """
    try:
        # Add additional security checks
        if not token or not isinstance(token, str):
            return None

        # Check for excessively long tokens (potential attack vector)
        if len(token) > 2048:
            return None

        payload = jwt.decode(
            token,
            settings.BETTER_AUTH_SECRET,
            algorithms=["HS256"]
        )

        # Additional validation checks
        # Check for either "sub" (subject) or "user_id" to support both formats
        user_id = payload.get("sub") or payload.get("user_id")
        if not user_id:
            return None

        # Check if token has expired (if exp claim exists)
        exp = payload.get("exp")
        if exp and isinstance(exp, int):
            if exp < time.time():
                return None

        return payload
    except InvalidTokenError:
        return None
    except Exception:
        # Catch any other exceptions during token verification
        return None


def get_current_user_id(credentials: HTTPAuthorizationCredentials = Depends(security)) -> str:
    """
    Get the current user ID from the JWT token
    """
    token = credentials.credentials
    payload = verify_token(token)

    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

    user_id = payload.get("sub") or payload.get("user_id")
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token: no user_id",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return user_id


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a plain password against a hashed password
    """
    print(f"Starting password verification")
    print(f"Plain password length: {len(plain_password)}")
    print(f"Hashed password: {hashed_password[:20]}..." if hashed_password else "None")

    # Truncate password to 72 bytes if necessary (bcrypt limitation)
    truncated_password = plain_password[:72] if len(plain_password) > 72 else plain_password
    print(f"Truncated password length: {len(truncated_password)}")

    try:
        result = pwd_context.verify(truncated_password, hashed_password)
        print(f"Password verification result: {result}")
        return result
    except ValueError as e:
        # Handle bcrypt password length error
        print(f"ValueError during password verification: {str(e)}")
        if "password cannot be longer than 72 bytes" in str(e):
            # Password was already truncated, but bcrypt still has an issue
            # Return False to indicate verification failure
            return False
        else:
            print(f"Unexpected ValueError: {str(e)}")
            raise e
    except Exception as e:
        # Handle other exceptions like the bcrypt version issue
        print(f"Exception during password verification: {str(e)}")
        import traceback
        traceback.print_exc()

        # Try to determine the type of hash and handle accordingly
        if isinstance(e, AttributeError) and "__about__" in str(e):
            # This is the known bcrypt version issue
            # Try to identify the hash type and handle appropriately
            if hashed_password.startswith('$2b$') or hashed_password.startswith('$2a$') or hashed_password.startswith('$2y$'):
                # This is a bcrypt hash, try to handle it differently
                try:
                    # Use bcrypt directly to check the password
                    import bcrypt
                    # Ensure the password is in bytes
                    password_bytes = truncated_password.encode('utf-8')
                    hashed_bytes = hashed_password.encode('utf-8')
                    result = bcrypt.checkpw(password_bytes, hashed_bytes)
                    print(f"Bcrypt direct check result: {result}")
                    return result
                except Exception as bcrypt_error:
                    print(f"Bcrypt direct check failed: {str(bcrypt_error)}")
                    return False
            else:
                # For other hash types (like argon2), return False
                return False
        else:
            return False


def get_password_hash(password: str) -> str:
    """
    Generate a hash for a plain password
    """
    # Truncate password to 72 bytes if necessary (bcrypt limitation)
    truncated_password = password[:72] if len(password) > 72 else password
    try:
        return pwd_context.hash(truncated_password)
    except ValueError as e:
        # Handle bcrypt password length error
        if "password cannot be longer than 72 bytes" in str(e):
            # Password was already truncated, but bcrypt still has an issue
            # Raise an error to indicate hashing failure
            raise ValueError("Password hashing failed due to bcrypt limitations")
        else:
            raise e


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """
    Create a JWT access token
    """
    to_encode = data.copy()

    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)  # Default 15 minutes

    to_encode.update({"exp": expire})

    encoded_jwt = jwt.encode(to_encode, settings.BETTER_AUTH_SECRET, algorithm="HS256")
    return encoded_jwt