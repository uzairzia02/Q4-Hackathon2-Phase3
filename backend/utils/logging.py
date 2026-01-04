"""
Logging utilities for the hackathon-todo application.
"""

import logging
from datetime import datetime
import os

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("app.log"),
        logging.StreamHandler()
    ]
)

# Create loggers for different purposes
app_logger = logging.getLogger("app")
security_logger = logging.getLogger("security")
audit_logger = logging.getLogger("audit")

# Set security logger to a higher level
security_logger.setLevel(logging.WARNING)


def log_security_event(event_type: str, user_id: str = None, ip_address: str = None, details: str = None):
    """
    Log a security-related event.
    
    Args:
        event_type: Type of security event (e.g., "login_attempt", "failed_auth", "data_access")
        user_id: ID of the user involved in the event
        ip_address: IP address of the request
        details: Additional details about the event
    """
    message = f"SECURITY_EVENT: {event_type}"
    if user_id:
        message += f" | USER_ID: {user_id}"
    if ip_address:
        message += f" | IP: {ip_address}"
    if details:
        message += f" | DETAILS: {details}"
    
    security_logger.warning(message)


def log_user_action(action: str, user_id: str, resource: str = None, details: str = None):
    """
    Log a user action for audit purposes.
    
    Args:
        action: The action performed (e.g., "create_task", "update_task", "delete_task")
        user_id: ID of the user performing the action
        resource: The resource being acted upon
        details: Additional details about the action
    """
    message = f"AUDIT: User {user_id} performed '{action}'"
    if resource:
        message += f" on resource '{resource}'"
    if details:
        message += f" | DETAILS: {details}"
    
    audit_logger.info(message)


def log_api_request(endpoint: str, method: str, user_id: str = None, status_code: int = None, response_time: float = None):
    """
    Log an API request.
    
    Args:
        endpoint: The API endpoint that was called
        method: The HTTP method used
        user_id: ID of the user making the request
        status_code: The HTTP status code returned
        response_time: Time taken to process the request in seconds
    """
    message = f"API_REQUEST: {method} {endpoint}"
    if user_id:
        message += f" | USER_ID: {user_id}"
    if status_code:
        message += f" | STATUS: {status_code}"
    if response_time:
        message += f" | TIME: {response_time:.3f}s"
    
    app_logger.info(message)