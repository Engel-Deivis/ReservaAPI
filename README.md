# ReservaAPI

API REST para gestión de reservas y citas desarrollada con Django + Python.

## Stack
- Python · Django · Django REST Framework
- SQLite3 · Swagger UI · Token Authentication

## Documentación en vivo
- Swagger UI: `/api/docs/`
- ReDoc: `/api/redoc/`
- Admin: `/admin/`

## Endpoints principales
| Método | Ruta | Descripción |
|--------|------|-------------|
| POST | /api/auth/registro/ | Crear cuenta |
| POST | /api/auth/login/ | Iniciar sesión |
| GET | /api/negocios/ | Listar negocios |
| GET | /api/servicios/ | Listar servicios |
| GET | /api/reservas/disponibilidad/ | Ver horarios libres |
| POST | /api/reservas/ | Crear reserva |

## Correr localmente
```bash
git clone https://github.com/Engel-Deivis/ReservaAPI
cd ReservaAPI
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Desarrollado por **Ángel David** · Solcraft