"""
Rate limiting utilities for the hackathon-todo application.
"""

from functools import wraps
from datetime import datetime, timedelta
from typing import Dict, Optional
import time

# Simple in-memory rate limiter for demonstration purposes
# In production, use Redis or similar for distributed rate limiting
class SimpleRateLimiter:
    def __init__(self):
        self.requests: Dict[str, list] = {}
    
    def is_allowed(self, identifier: str, max_requests: int, window_seconds: int) -> bool:
        """
        Check if a request from the given identifier is allowed.
        
        Args:
            identifier: Unique identifier for the client (e.g., IP address)
            max_requests: Maximum number of requests allowed
            window_seconds: Time window in seconds
            
        Returns:
            bool: True if request is allowed, False otherwise
        """
        now = time.time()
        window_start = now - window_seconds
        
        # Clean up old requests
        if identifier in self.requests:
            self.requests[identifier] = [
                req_time for req_time in self.requests[identifier] 
                if req_time > window_start
            ]
        else:
            self.requests[identifier] = []
        
        # Check if we're under the limit
        if len(self.requests[identifier]) < max_requests:
            self.requests[identifier].append(now)
            return True
        
        return False

# Create a global rate limiter instance
rate_limiter = SimpleRateLimiter()

def rate_limit(max_requests: int, window_seconds: int):
    """
    Decorator to apply rate limiting to a function.
    
    Args:
        max_requests: Maximum number of requests allowed
        window_seconds: Time window in seconds
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # In a real implementation, you'd extract the client identifier
            # from the request (e.g., IP address)
            client_id = kwargs.get('request', {}).get('client', {}).get('host', 'unknown')
            
            if not rate_limiter.is_allowed(client_id, max_requests, window_seconds):
                from fastapi import HTTPException, status
                raise HTTPException(
                    status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                    detail="Rate limit exceeded"
                )
            
            return func(*args, **kwargs)
        return wrapper
    return decorator