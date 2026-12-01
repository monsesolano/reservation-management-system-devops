from sqlalchemy import ForeignKey, Integer, String, Time, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base


class ClassSchedule(Base):
    __tablename__ = "class_schedules"
    __table_args__ = (
        UniqueConstraint("clase_id", "dia_semana", "hora_inicio", name="uq_clase_dia_hora"),
    )

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    clase_id: Mapped[str] = mapped_column(ForeignKey("yoga_classes.id"), nullable=False)
    dia_semana: Mapped[int] = mapped_column(Integer, nullable=False)   # 0=lunes ... 6=domingo
    hora_inicio: Mapped[str] = mapped_column(Time, nullable=False)
    hora_fin: Mapped[str] = mapped_column(Time, nullable=False)
    sala: Mapped[str] = mapped_column(String(50), default="Sala 1")
    capacidad: Mapped[int] = mapped_column(Integer, default=15)

    clase: Mapped["YogaClass"] = relationship(back_populates="horarios")
    reservas: Mapped[list["Booking"]] = relationship(back_populates="horario")