import os 
from sqlmodel import SQLModel, create_engine, Session

# URL de conexion a la base de datos (inyectada por Docker/variables de entorno)
database_url = os.getenv("DATABASE_URL", "postgresql://user:pass@localhost/db")

# Objeto principal de conexion de SQLModel hacia Postgres
engine = create_engine(database_url)

def get_session():
    """
    Dependencia de FastAPI
    Abre una sesion a la base de datos para cada request
    y se encarga de cerrarla automaticamente al terminar
    """
    with Session(engine) as session:
        yield session
