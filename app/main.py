from fastapi import Depends, FastAPI

from app.models import User
from app.routers import auth, clases, horarios
from app.routers.deps import current_user

app = FastAPI(title="YogaReservas API", version="0.1.0")

app.include_router(auth.router)
app.include_router(clases.router)
app.include_router(horarios.router)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/me")
def perfil(usuario: User = Depends(current_user)):
    return {
        "id": usuario.id,
        "nombre": usuario.nombre,
        "email": usuario.email,
        "es_admin": usuario.es_admin,
    }