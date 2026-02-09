from sqlmodel import create_engine, Session
import os

# Use the same connection string as backend for now
DATABASE_URL = os.environ.get("DATABASE_URL")

engine = create_engine(DATABASE_URL)

def get_session():
    with Session(engine) as session:
        yield session
