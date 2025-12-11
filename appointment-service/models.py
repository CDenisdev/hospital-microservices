from datetime import datetime
from typing import Optional 
from sqlmodel import Field, SQLModel
import uuid

class Appointment(SQLModel, table=True):
    id: Optional[uuid.UUID] = Field(default_factory=uuid.uuid4, primary_key=True)

    # Relaciones "LOGICAS" (Solo se guarda los ids)
    patient_id: uuid.UUID
    doctor_id: uuid.UUID

    # Datos del turno 
    date_time: datetime 
    reason: str
    status: str = Field(default= "PENDIENTE")  # PENDIENTE, CONFIRMADO, CANCELADO, DONE