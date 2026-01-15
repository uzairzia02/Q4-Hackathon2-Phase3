from fastapi import HTTPException, status
from typing import Optional
import logging


# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DetailedHTTPException(HTTPException):
    """
    Custom HTTP exception that includes detailed error codes for developers
    while maintaining user-friendly messages
    """
    def __init__(
        self,
        status_code: int,
        detail: str,
        error_code: str,
        dev_detail: Optional[str] = None
    ):
        super().__init__(status_code=status_code, detail=detail)
        self.error_code = error_code
        self.dev_detail = dev_detail


def create_error_response(user_message: str, error_code: str, dev_detail: Optional[str] = None):
    """
    Create a standardized error response with both user-friendly and developer details
    """
    error_response = {
        "error": user_message,
        "code": error_code
    }

    if dev_detail:
        error_response["dev_detail"] = dev_detail

    return error_response


def handle_error(
    error: Exception, 
    user_message: str, 
    error_code: str, 
    status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR
) -> DetailedHTTPException:
    """
    Generic error handler that creates detailed error responses
    """
    # Log the actual error for developers
    logger.error(f"Error occurred: {str(error)}", exc_info=True)
    
    # Create a detailed error for developers but user-friendly for end users
    dev_detail = str(error) if str(error) != user_message else None
    
    return DetailedHTTPException(
        status_code=status_code,
        detail={
            "error": user_message,
            "code": error_code,
            "dev_detail": dev_detail
        },
        error_code=error_code,
        dev_detail=dev_detail
    )


# Specific error handlers
def unauthorized_error(detail: str = "Unauthorized") -> DetailedHTTPException:
    return DetailedHTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail={"error": detail, "code": "UNAUTHORIZED"},
        error_code="UNAUTHORIZED"
    )


def forbidden_error(detail: str = "Forbidden") -> DetailedHTTPException:
    return DetailedHTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail={"error": detail, "code": "FORBIDDEN"},
        error_code="FORBIDDEN"
    )


def not_found_error(detail: str = "Not found") -> DetailedHTTPException:
    return DetailedHTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail={"error": detail, "code": "NOT_FOUND"},
        error_code="NOT_FOUND"
    )


def validation_error(detail: str = "Validation error") -> DetailedHTTPException:
    return DetailedHTTPException(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        detail={"error": detail, "code": "VALIDATION_ERROR"},
        error_code="VALIDATION_ERROR"
    )


def rate_limit_error(detail: str = "Rate limit exceeded") -> DetailedHTTPException:
    return DetailedHTTPException(
        status_code=status.HTTP_429_TOO_MANY_REQUESTS,
        detail={"error": detail, "code": "RATE_LIMIT_EXCEEDED"},
        error_code="RATE_LIMIT_EXCEEDED"
    )