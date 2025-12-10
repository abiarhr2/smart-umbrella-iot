

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# SQLite database stored in umbrella.db
DATABASE_URL = "sqlite:///./umbrella.db"

# Engine = connection to the database
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}  # Required for SQLite multithreading
)

# Session = the object used to read/write DB rows
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base = parent class for all ORM models
Base = declarative_base()
