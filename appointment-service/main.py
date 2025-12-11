import os
import requests
from fastapi import FastAPI, Depends, HTTPException, status
from sqlmodel import Session, select, SQLModel
from typing import List
import uuid 
from fastapi.security import HTTPAuthorizationCredentials

from database import engine, get_session
from models import Appointment
from schemas import AppointmentCreate, AppointmentRead
from security import get_current_user, security

app = FastAPI()

PATIENTS_SERVICE_URL = os.getenv("PATIENTS_SERVICE_URL", "http://localhost:8001/patients")

@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)

#--CREAR TURNO--
@app.post("/appointments", response_model=AppointmentRead)
def create_appointment(
    appointment_data: AppointmentCreate,
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user),   # Esto por que necesitamos saber quien crea el turno
    credentials: HTTPAuthorizationCredentials = Depends(security)
    ):
    print(f"🐧 Validando paciente {appointment_data.patient_id}...")
    
    token = credentials.credentials
    headers = {"Authorization": f"Bearer {token}"}
    try:
        response = requests.get(PATIENTS_SERVICE_URL, headers=headers)
    except Exception as e:
        print(f"Error de conexion con patient-service: {e}")
        raise HTTPException(status_code=503, detail="El servicio de pacientes no responde")
    
    if response.status_code != 200:
        raise HTTPException(status_code=503, detail = "El servicio de pacientes no responde correctamente")
        # Buscamos si el ID existe en la lista (ineficiente pero funcional para aprender)
    pacientes = response.json()
    existe = False
    for p in pacientes:
        if p['id'] == str(appointment_data.patient_id):
            existe = True
            break
                
    if not existe:
        raise HTTPException(status_code=404, detail="Ese paciente no existe en la base de datos oficial")

    # Si pasa la validación, creamos el turno
    fake_doctor_id = uuid.uuid4()
        
    new_appointment = Appointment(
        patient_id=appointment_data.patient_id,
        doctor_id=fake_doctor_id,
        date_time=appointment_data.date_time,
        reason=appointment_data.reason,
        status="PENDIENTE"
    )
        
    session.add(new_appointment)
    session.commit()
    session.refresh(new_appointment)
        
    return new_appointment

# LISTAR TURNOS
@app.get("/appointments", response_model=List[AppointmentRead])
def read_appointments(session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    return session.exec(select(Appointment)).all()