from fastapi import Request, HTTPException, status
from typing import Dict
from datetime import datetime, timedelta
from collections import defaultdict
import time


class RateLimiter:
    def __init__(self, requests: int = 100, window: int = 3600):  # 100 requests per hour
        self.requests = requests
        self.window = window
        self.requests_log: Dict[str, list] = defaultdict(list)

    def is_allowed(self, user_id: str) -> bool:
        now = time.time()
        # Remove requests that are outside the current window
        self.requests_log[user_id] = [
            req_time for req_time in self.requests_log[user_id] 
            if now - req_time < self.window
        ]
        
        # Check if the user has exceeded the limit
        if len(self.requests_log[user_id]) >= self.requests:
            return False
        
        # Add the current request to the log
        self.requests_log[user_id].append(now)
        return True


# Initialize the rate limiter with default settings
rate_limiter = RateLimiter()


def check_rate_limit(request: Request, user_id: str) -> bool:
    """
    Check if the user is allowed to make a request based on rate limiting
    """
    if not rate_limiter.is_allowed(user_id):
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail={
                "error": "Rate limit exceeded",
                "message": f"User {user_id} has exceeded the rate limit of {rate_limiter.requests} requests per hour",
                "code": "RATE_LIMIT_EXCEEDED"
            }
        )
    return True