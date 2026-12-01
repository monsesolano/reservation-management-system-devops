from datetime import date, datetime
from sqlalchemy import Date, DateTime, ForeignKey, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base


class Booking(Base):
    __tablename__ = "bookings"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    usuario_id: Mapped[str] = mapped_column(ForeignKey("users.id"), nullable=False)
    horario_id: Mapped[str] = mapped_column(ForeignKey("class_schedules.id"), nullable=False)
    fecha: Mapped[date] = mapped_column(Date, nullable=False)          # fecha concreta de la clase
    estado: Mapped[str] = mapped_column(String(20), default="confirmada")  # confirmada / cancelada
    creada_en: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    usuario: Mapped["User"] = relationship(back_populates="reservas")
    horario: Mapped["ClassSchedule"] = relationship(back_populates="reservas")