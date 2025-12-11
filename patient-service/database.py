import os 
from sqlmodel import SQLModel, create_engine, Session


database_url = os.getenv("DATABASE_URL", "postgresql://user:pass@localhost/db")

engine = create_engine(database_url)
def get_session():
    with Session(engine) as session:
        yield session
