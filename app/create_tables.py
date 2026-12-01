from app.database import Base, engine
from app import models  # noqa: F401  este import registra las 4 entidades

Base.metadata.create_all(bind=engine)
print("Tablas creadas")