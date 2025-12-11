from typing import Optional 
from sqlmodel import Field, SQLModel
import uuid # Librería para generar identificadores únicos

# table=True indica #Oye SQLModel, crea unatabla en la DB para esto
class User(SQLModel, table=True):
    """
    Modelo de usuario del sistema de autenticacion
    Se persiste en la base de datos auth_db.
    """
    # Usamos UUID como primari key para evitar colisiones entre microservicios 
    id: Optional[uuid.UUID] = Field(default_factory=uuid.uuid4, primary_key=True)

    # El email identifica al usuario y debe ser unico 
    email: str = Field(index=True, unique=True)

    # Aqui guardamos la contra hasheada (nunca texto plano)
    password: str

    # Roles: "admin", "doctor", "recepcionista" Por el momento solo tenemos recepcionista como default 
    role: str = Field(default= "receptionist")