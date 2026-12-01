from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, ConfigDict, EmailStr, Field
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User
from app.services import auth_service

router = APIRouter(prefix="/auth", tags=["auth"])


class UserCreate(BaseModel):
    nombre: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8)
    telefono: str | None = None


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    nombre: str
    email: EmailStr
    es_admin: bool


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


@router.post("/registro", response_model=UserOut, status_code=201)
def registrar(datos: UserCreate, db: Session = Depends(get_db)):
    existe = db.query(User).filter(User.email == datos.email).first()
    if existe:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Ese email ya está registrado",
        )
    user = User(
        id=str(uuid4()),
        nombre=datos.nombre,
        email=datos.email,
        telefono=datos.telefono,
        hashed_password=auth_service.hash_password(datos.password),
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@router.post("/login", response_model=TokenResponse)
def login(datos: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == datos.email).first()
    if not user or not auth_service.verify_password(
        datos.password, user.hashed_password
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email o contraseña incorrectos",
        )
    token = auth_service.create_access_token(user.email)
    return TokenResponse(access_token=token)