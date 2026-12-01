# YogaReservas API 🧘‍♀️

Sistema de reservas para clases de yoga. Proyecto de aprendizaje DevOps:
API con FastAPI → Docker → CI/CD → Kubernetes.

## Stack

- **FastAPI** + Uvicorn (servidor ASGI)
- **PostgreSQL** con SQLAlchemy y psycopg3
- **Autenticación JWT** (python-jose + bcrypt)
- **Tests**: pytest (5 tests, SQLite en memoria)

## Setup local

```bash
# 1. Clonar y crear entorno virtual
git clone https://github.com/TU_USUARIO/class-booking.git
cd class-booking
python3 -m venv venv
source venv/bin/activate

# 2. Instalar dependencias (versiones fijadas con ==)
pip install -r requirements.txt

# 3. Configurar variables de entorno
cp .env.example .env
# Editar .env con tu contraseña de Postgres y una SECRET_KEY real

# 4. Crear la base de datos
createdb booking

# 5. Crear las tablas
python -c "from app.database import Base; import app.models; Base.metadata.create_all()"
```

## Correr

```bash
uvicorn app.main\:app --reload
```

- API: http://localhost:8000
- Documentación interactiva (Swagger): http://localhost:8000/docs

## Tests

```bash
pytest -v
```

Los tests corren sobre SQLite en memoria: no tocan la base de datos real
y se ejecutan en ~2 segundos.

## Endpoints

| Método | Ruta | Descripción | Auth |
|---|---|---|---|
| GET | /health | Healthcheck | Pública |
| POST | /auth/registro | Registrar usuario | Pública |
| POST | /auth/login | Login, devuelve JWT | Pública |
| GET | /me | Perfil del usuario autenticado | Token |
| GET | /clases | Listar clases | Pública |
| POST | /clases | Crear clase | Admin |
| GET | /clases/{id} | Ver una clase | Pública |
| PUT | /clases/{id} | Editar clase | Admin |
| DELETE | /clases/{id} | Borrar clase | Admin |
| GET | /horarios | Listar horarios | Pública |
| POST | /horarios | Crear horario | Admin |
| DELETE | /horarios/{id} | Borrar horario | Admin |

## Estructura

```text
app/
├── main.py              # App FastAPI y rutas raíz
├── config.py            # Settings con pydantic-settings (.env)
├── database.py          # Engine y sesión de SQLAlchemy
├── models/              # Entidades: User, YogaClass, ClassSchedule, Booking
├── routers/
│   ├── deps.py          # current_user y require_admin (seguridad)
│   ├── auth.py          # /auth: registro y login
│   ├── clases.py        # /clases: CRUD de clases
│   └── horarios.py      # /horarios: CRUD de horarios
├── services/
│   └── auth_service.py  # Hash bcrypt y firma de JWT
└── tests/               # pytest: auth, control de acceso, CRUD
```

## Decisiones técnicas

- **Versiones fijadas con `==`** en requirements.txt para que el repo
  reconstruya siempre el mismo entorno (lección aprendida: passlib 1.7.4
  es incompatible con bcrypt 5.x)
- **Login sin fuga de información**: el mismo 401 "Email o contraseña
  incorrectos" para email inexistente y para password incorrecta, para
  evitar user enumeration
- **Validación en dos capas**: reglas de negocio en Python (errores
  legibles) y constraints en la base de datos como última línea de
  defensa (ej: horario duplicado → 409)
- **Semántica HTTP correcta**: 401 sin token o con token inválido,
  403 con token válido pero sin permisos de admin

## Progreso del proyecto

- [x] **Semana 1**: API con auth JWT, CRUD de clases y horarios, 5 tests
- [ ] Semana 2: Reservas (cupos, cancelaciones)
- [ ] Semana 3: Docker + Docker Compose
- [ ] Semana 4: CI/CD con GitHub Actions
- [ ] Semana 5: Kubernetes + HPA