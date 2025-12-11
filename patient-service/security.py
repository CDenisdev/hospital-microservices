import os
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError, jwt

# LEEMOS DEL ENTORNO POR SEGURIDAD
SECRET_KEY = os.getenv("SECRET_KEY", "secreto_por_defecto_inseguro")
ALGORITHM = os.getenv("ALGORITHM", "HS256")

# Esto le dice a FasAPI para que busque el token en el header 
#oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")
security = HTTPBearer()
def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """
    Valida el token. Si es falso o vencido
    """
    token = credentials.credentials

    credentials_exception = HTTPException(
        status_code = status.HTTP_401_UNAUTHORIZED,
        detail = "No se pudieron validar las credenciales",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try: 
        # Con esto decodificamos el token 
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        role: str = payload.get("role")

        if email is None:
            raise credentials_exception
        
        return {"email": email, "role":role}

    except JWTError:
        raise credentials_exception