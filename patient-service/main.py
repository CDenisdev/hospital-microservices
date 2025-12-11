from fastapi import FastAPI, Depends, HTTPException, status
from sqlmodel import SQLModel, Session, select
from database import engine, get_session
from models import Patient # Importar para que SQLModel lo detecte
from schemas import PatientCreate, PatientRead
from security import get_current_user  # Esto seria un portero 
from typing import List

app = FastAPI()

@app.on_event("startup")
def on_startup():
    print("🏥 Iniciando Servicio de Pacientes...")
    SQLModel.metadata.create_all(engine)
    print("✅ Tablas de Pacientes creadas.")

# Crear pacientes solo para usuarios logueados
@app.post("/patients", response_model=PatientRead, status_code=status.HTTP_201_CREATED)
def create_patient(
    patient_data: PatientCreate,
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user) # Esta seria la seguridad 
):
    print(f"Usuario solicitante:{current_user['email']}")  # Con esto vemos quien pide

    # Validad que no exista el DNI
    existing_patient = session.exec(select(Patient).where(Patient.dni == patient_data.dni)).first()
    if existing_patient:
        raise HTTPException(status_code=400, detail="Ya existe un paciente con ese DNI")

    # Crear paciente
    new_patient = Patient(**patient_data.model_dump())

    # 3. Guardar 
    session.add(new_patient)
    session.commit()
    session.refresh(new_patient)

    return new_patient

# Buscar un paciente por DNI 
@app.get("/patients/{dni}", response_model=PatientRead)
def read_patient_by_dni(
    dni: str,
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    # Buscamos donde el DNI coincida 
    patient = session.exec(select(Patient).where(Patient.dni == dni)).first()

    if not patient:
        raise HTTPException(status_code=404, detail="Paciente no encontrado")
    
    return patient


@app.get("/patients",response_model=List[PatientRead])
def read_patients(
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user) # Tambien protegido
):
    print(f"El usuario {current_user['email']} esta espiando la lista... ")
    patients = session.exec(select(Patient)).all()
    return patients