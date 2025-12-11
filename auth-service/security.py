import os
from datetime import datetime, timedelta
from typing import Optional 
from jose import JWTError, jwt
from passlib.context import CryptContext

# Configuracion (En un trabajo real, esto va en variables de entorno)
# LEEMOS DEL ENTORNO
SECRET_KEY = os.getenv("SECRET_KEY", "secreto_por_defecto_inseguro")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 1140))


pwd_context = CryptContext(schemes=["bcrypt"], deprecated= "auto")

def get_password_hash(password: str) -> str:
    """
    Recibe una contraseña en texto plano y devuelve su hash seguro usando bcrpt
    Este valor es el que se guarda en la base de datos.
    """
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Compara una contraseña en texto plano con el hash almacenado.
    Devuelve True si coinciden, False en caso contrario.
    """
    return pwd_context.verify(plain_password, hashed_password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """
    Genera un JWT firmado con SECRET_KEY.
    - data: payload base (por ejemplo {"sub": email, "role":rol})
    - expires_delta: permite personalizar la duracion del token.
    """
    to_encode = data.copy()

    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    # Agregamos la fecha de expiracion al token
    to_encode.update({"exp": expire})

    # Firmamos el token
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt