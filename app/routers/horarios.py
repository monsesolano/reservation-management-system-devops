from datetime import time
from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import ClassSchedule, YogaClass
from app.routers.deps import require_admin

router = APIRouter(prefix="/horarios", tags=["horarios"])


class HorarioCreate(BaseModel):
    clase_id: str
    dia_semana: int = Field(ge=0, le=6)  # 0=lunes ... 6=domingo
    hora_inicio: time
    hora_fin: time
    sala: str = Field(default="Sala 1", max_length=50)
    capacidad: int = Field(default=15, ge=1, le=50)


class HorarioOut(HorarioCreate):
    model_config = ConfigDict(from_attributes=True)

    id: str


@router.get("", response_model=list[HorarioOut])
def listar_horarios(db: Session = Depends(get_db)):
    return db.query(ClassSchedule).all()


@router.post("", response_model=HorarioOut, status_code=201)
def crear_horario(
    datos: HorarioCreate, db: Session = Depends(get_db), admin=Depends(require_admin)
):
    if datos.hora_fin <= datos.hora_inicio:
        raise HTTPException(400, "hora_fin debe ser mayor que hora_inicio")
    if not db.get(YogaClass, datos.clase_id):
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Clase no encontrada")
    horario = ClassSchedule(id=str(uuid4()), **datos.model_dump())
    db.add(horario)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Ese horario ya existe para esa clase")
    db.refresh(horario)
    return horario


@router.delete("/{horario_id}", status_code=204)
def borrar_horario(
    horario_id: str, db: Session = Depends(get_db), admin=Depends(require_admin)
):
    horario = db.get(ClassSchedule, horario_id)
    if not horario:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Horario no encontrado")
    db.delete(horario)
    db.commit()