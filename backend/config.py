from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    # Database settings
    DATABASE_URL: str = os.getenv("DATABASE_URL", "")
    POSTGRES_URL: Optional[str] = os.getenv("POSTGRES_URL")
    POSTGRES_URL_NON_POOLING: Optional[str] = os.getenv("POSTGRES_URL_NON_POOLING")
    POSTGRES_USER: Optional[str] = os.getenv("POSTGRES_USER")
    POSTGRES_HOST: Optional[str] = os.getenv("POSTGRES_HOST")
    POSTGRES_PASSWORD: Optional[str] = os.getenv("POSTGRES_PASSWORD")
    POSTGRES_DATABASE: Optional[str] = os.getenv("POSTGRES_DATABASE")
    POSTGRES_URL_NO_SSL: Optional[str] = os.getenv("POSTGRES_URL_NO_SSL")
    POSTGRES_PRISMA_URL: Optional[str] = os.getenv("POSTGRES_PRISMA_URL")

    # Auth settings
    BETTER_AUTH_SECRET: str = os.getenv("BETTER_AUTH_SECRET", "")

    # API settings
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    COHERE_API_KEY: str = os.getenv("COHERE_API_KEY", "")

    # Rate limiting
    RATE_LIMIT_REQUESTS: int = int(os.getenv("RATE_LIMIT_REQUESTS", "100"))
    RATE_LIMIT_WINDOW: int = int(os.getenv("RATE_LIMIT_WINDOW", "3600"))  # 1 hour in seconds

    # Token management
    MAX_CONTEXT_MESSAGES: int = int(os.getenv("MAX_CONTEXT_MESSAGES", "50"))

    # Domain key for OpenAI ChatKit
    NEXT_PUBLIC_OPENAI_DOMAIN_KEY: Optional[str] = os.getenv("NEXT_PUBLIC_OPENAI_DOMAIN_KEY")
    NEXT_PUBLIC_STACK_PROJECT_ID: Optional[str] = os.getenv("NEXT_PUBLIC_STACK_PROJECT_ID")
    NEXT_PUBLIC_STACK_PUBLISHABLE_CLIENT_KEY: Optional[str] = os.getenv("NEXT_PUBLIC_STACK_PUBLISHABLE_CLIENT_KEY")
    STACK_SECRET_SERVER_KEY: Optional[str] = os.getenv("STACK_SECRET_SERVER_KEY")

    class Config:
        env_file = ".env"


settings = Settings()