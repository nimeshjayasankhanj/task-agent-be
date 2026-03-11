import os

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Use an environment variable for safety; set DATABASE_URL in your env.
# Example: postgresql://postgres:your_password@localhost:5432/mydb
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:Nimesh%40123@localhost:5432/task-agent",
)

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

