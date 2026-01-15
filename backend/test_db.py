from config import settings
from sqlmodel import create_engine
from sqlalchemy import text
import asyncio

def test_connection():
    try:
        print("Attempting to connect to:", settings.DATABASE_URL.replace(settings.DATABASE_URL.split(':')[2].split('@')[0], '***:***'))  # Mask the password
        engine = create_engine(settings.DATABASE_URL)
        with engine.connect() as conn:
            result = conn.execute(text('SELECT 1'))
            print('Database connection successful!')
            print('Result:', result.fetchone())
            return True
    except Exception as e:
        print('Database connection failed:', str(e))
        return False

if __name__ == "__main__":
    test_connection()