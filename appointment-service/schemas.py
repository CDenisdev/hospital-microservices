from pydantic import BaseModel
from datetime import datetime
import uuid 

class AppointmentCreate(BaseModel):
    patient_id: uuid.UUID
    date_time: datetime
    reason: str

class AppointmentRead(AppointmentCreate):
    id: uuid.UUID
    doctor_id: uuid.UUID # El doctor lo sacamos del token, no lo mandamos del usuario 
    status: str
    