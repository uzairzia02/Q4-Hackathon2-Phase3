from sqlmodel import create_engine, Session, SQLModel
from config import settings
from models import UserBase, Task, Conversation, Message
from sqlalchemy.pool import QueuePool


# Create the database engine with proper SSL settings for Neon
def create_db_engine():
    # Check if it's a PostgreSQL connection
    if settings.DATABASE_URL.startswith("postgresql://"):
        # Add connection parameters for Neon PostgreSQL
        return create_engine(
            settings.DATABASE_URL,
            poolclass=QueuePool,
            pool_size=5,
            max_overflow=10,
            pool_pre_ping=True,
            pool_recycle=300,
            echo=True
        )
    else:
        # For SQLite or other databases
        return create_engine(settings.DATABASE_URL, echo=True)


engine = create_db_engine()


def get_session():
    with Session(engine) as session:
        yield session


# Create all tables
def create_tables():
    SQLModel.metadata.create_all(engine)