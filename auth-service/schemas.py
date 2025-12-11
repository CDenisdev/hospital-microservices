from pydantic import BaseModel, EmailStr
import uuid

# Esquema para recibir datos al registrarse
class UserCreate(BaseModel):
    """
    Datos que el cliente envia para registrar un nuevo usuario.
    """
    email: EmailStr # Valida que tenga formato @
    password: str   # La contrase;a llegara en texto plano y se hasheara en el servicio

class UserRead(BaseModel):
    """
    Datos que devolvemos al cliente liego de crear o consultar un usuario.
    No incluye la contraseña.
    """
    id: uuid.UUID
    email: str
    role: str
    