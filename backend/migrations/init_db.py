"""
Database migration script for hackathon-todo

This script handles database setup and migrations for the hackathon-todo application.
"""

import sys
import os

# Add the project root to the Python path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from sqlmodel import SQLModel, create_engine
from models import User, Task
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get database URL from environment
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./test.db")

# Create the database engine
engine = create_engine(DATABASE_URL, echo=True)

def create_db_and_tables():
    """
    Create database tables.
    """
    # Drop all tables (this is for development only - don't use in production!)
    SQLModel.metadata.drop_all(engine)

    # Create all tables with new schema
    SQLModel.metadata.create_all(engine)
    print("Database tables recreated successfully with new schema!")

if __name__ == "__main__":
    create_db_and_tables()