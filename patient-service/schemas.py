from pydantic import BaseModel
from datetime import date
from typing import Optional
import uuid

class PatientCreate(BaseModel):
    first_name: str
    last_name: str
    dni: str
    birth_date: date
    email: Optional[str] = None
    phone: Optional[str] = None

class PatientRead(PatientCreate):
    id: uuid.UUID
