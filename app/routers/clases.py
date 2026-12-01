from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import YogaClass
from app.routers.deps import require_admin

router = APIRouter(prefix="/clases", tags=["clases"])


class ClaseCreate(BaseModel):
    nombre: str = Field(min_length=2, max_length=100)
    instructor: str = Field(min_length=2, max_length=100)
    descripcion: str | None = None
    nivel: int = Field(default=1, ge=1, le=3)


class ClaseOut(ClaseCreate):
    model_config = ConfigDict(from_attributes=True)

    id: str


class ClaseUpdate(BaseModel):
    nombre: str | None = Field(default=None, min_length=2, max_length=100)
    instructor: str | None = Field(default=None, min_length=2, max_length=100)
    descripcion: str | None = None
    nivel: int | None = Field(default=None, ge=1, le=3)


@router.get("", response_model=list[ClaseOut])
def listar_clases(db: Session = Depends(get_db)):
    return db.query(YogaClass).all()


@router.get("/{clase_id}", response_model=ClaseOut)
def obtener_clase(clase_id: str, db: Session = Depends(get_db)):
    clase = db.get(YogaClass, clase_id)
    if not clase:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Clase no encontrada")
    return clase


@router.post("", response_model=ClaseOut, status_code=201)
def crear_clase(
    datos: ClaseCreate, db: Session = Depends(get_db), admin=Depends(require_admin)
):
    clase = YogaClass(id=str(uuid4()), **datos.model_dump())
    db.add(clase)
    db.commit()
    db.refresh(clase)
    return clase


@router.put("/{clase_id}", response_model=ClaseOut)
def actualizar_clase(
    clase_id: str,
    datos: ClaseUpdate,
    db: Session = Depends(get_db),
    admin=Depends(require_admin),
):
    clase = db.get(YogaClass, clase_id)
    if not clase:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Clase no encontrada")
    for campo, valor in datos.model_dump(exclude_unset=True).items():
        setattr(clase, campo, valor)
    db.commit()
    db.refresh(clase)
    return clase


@router.delete("/{clase_id}", status_code=204)
def borrar_clase(
    clase_id: str, db: Session = Depends(get_db), admin=Depends(require_admin)
):
    clase = db.get(YogaClass, clase_id)
    if not clase:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Clase no encontrada")
    db.delete(clase)
    db.commit()