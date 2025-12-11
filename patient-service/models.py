from datetime import date, datetime
from typing import Optional
from sqlmodel import Field, SQLModel
import uuid

class Patient(SQLModel, table=True):
    id: Optional[uuid.UUID] = Field(default_factory=uuid.uuid4, primary_key=True)
    
    # Datos básicos
    first_name: str
    last_name: str
    dni: str = Field(index=True, unique=True) # El DNI es único
    birth_date: date
    email: Optional[str] = None
    phone: Optional[str] = None
    
    # Auditoría (Cuándo se creó)
    created_at: datetime = Field(default_factory=datetime.utcnow)