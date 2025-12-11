import traceback # <-- IMPORTATE PARA DEBUGG
from fastapi import FastAPI, Depends, HTTPException, status
from sqlmodel import Session, select, SQLModel
from database import engine, get_session
from models import User # IMPORTANTE o si no SQLModel no sabe que existe
from schemas import UserCreate, UserRead
from security import get_password_hash
from fastapi.security import OAuth2PasswordRequestForm
from security import verify_password, create_access_token 

app = FastAPI()

# Este evento corre justo cuando inicias el servidor
@app.on_event("startup")
def on_startup():
    try:
            # Lee todos los modelos importados y crea las tablas en Postgres
        SQLModel.metadata.create_all(engine)
        print("Tablas creadas (o verificadas) con exito.")
    except Exception as e:
        print(f"ERROR AL INICIAR DB: {e}")
        traceback.print_exc()

# Endpoint de registro 
@app.post("/register", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def register_user(user_data: UserCreate, session: Session = Depends(get_session)):
    """
    Registra un nuevo usuario en el sistema:
    - Verifica que el email no este ya registrado.
    - Hashea la contraseña antes de guardarla.
    - Devuelve el usuario creado (sin la contraseña)
    """
    print(" 1. Entró al endpoint /register")
    
    try:
        print(f"🐧 2. Datos recibidos: {user_data.email}")
        """
        Recibe email y contrasenha 
        Crea el usuario en la DB con contrasenha encriptada
        """
        # 1. Validar si el usuario ya existe 
        # Hacemos una query: SELECT * FROM user WHERE email = ...
        print(" 3. Buscando usuario en DB...")
        existing_user = session.exec(select(User).where(User.email == user_data.email)).first()

        if existing_user:
            print("El usuario ya existe")
            raise HTTPException(status_code=400, detail="Este email ya esta registrado broo")

        # 2. Encriptar contrasenha 
        hashed_pwd = get_password_hash(user_data.password)

        # 3. Crea el objeto Usuario (Modelo de DB)
        new_user = User(
            email=user_data.email,
            password=hashed_pwd,
            role="receptionist" #Por defecto todos entran como recepcionista
        )
        # 4. Guardar en DB
        session.add(new_user)
        session.commit()
        session.refresh(new_user)  # Recargamos el objeto para obtener el ID generado

        # 5. Devolver (Fast Api filtrara el password usando UserRead)
        return new_user
    except Exception as e:
        # AQUÍ ESTÁ LA CLAVE: Si algo falla, esto lo imprimirá en la consola
        print(f"\n ERROR CRÍTICO CAPTURADO: {e}")
        traceback.print_exc() 
        raise HTTPException(status_code=500, detail=f"Falló el servidor: {str(e)}")

# --- ENDPOINT DE LOGIN ---
@app.post("/login")
def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), session: Session = Depends(get_session)):
    """
    Valida las credenciales del usuario y, si son correctas,
    genera y devuelve un token JWT.
    """
    # 1. Buscar el usuario por Email
    # Nota: OAuth2PasswordRequestForm usa "username" aunque nosotros usemos email
    user = session.exec(select(User).where(User.email == form_data.username)).first()
    
    # 2. Validar credenciales 
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuario o contraseña incorrectos",
            headers={"WWW-Authenticate":"Bearer"}
        )
    
    if not verify_password(form_data.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuario o contraseña incorrectos",
            headers={"WWW-Authenticate":"Bearer"}
        )
    
    # 3. Generar el Token con el email y el rol del usuario
    access_token = create_access_token(data={"sub": user.email, "role": user.role})
    
    # 4. Devolver el Token al cliente
    return {"access_token": access_token, "token_type": "bearer"}



@app.get("/")
def read_root():
    return {"message": "Auth service esta vivo y conectado"}
