from sqlalchemy import Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base


class YogaClass(Base):
    __tablename__ = "yoga_classes"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100), nullable=False)   # ej. "Vinyasa Flow"
    instructor: Mapped[str] = mapped_column(String(100), nullable=False)
    descripcion: Mapped[str | None] = mapped_column(Text)
    nivel: Mapped[int] = mapped_column(Integer, default=1)             # 1 principiante, 2 intermedio, 3 avanzado

    horarios: Mapped[list["ClassSchedule"]] = relationship(back_populates="clase")