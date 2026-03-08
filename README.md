# asiri-api

Backend de la landing page Asiri. Construido con FastAPI y Supabase.

## Requisitos

- Python 3.12+

## Setup

**1. Crear y activar el entorno virtual**

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Mac/Linux
source .venv/bin/activate
```

**2. Instalar dependencias**

```bash
pip install -r requirements.txt
```

**3. Configurar variables de entorno**

Copiar el archivo de ejemplo y completar con las credenciales reales:

```bash
cp .env.example .env
```

Editar `.env`:

```env
SUPABASE_URL=https://xxxxxxxxxxxxxxxxxxxx.supabase.co
SUPABASE_KEY=sb_secret_...   # service_role key (Settings → API en Supabase)
API_KEY=...                  # clave secreta para endpoints admin
```

## Levantar el servidor

```bash
# Con hot reload (desarrollo)
uvicorn app.main:app --reload

# Sin hot reload (producción local)
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

La API queda disponible en `http://localhost:8000`.
Documentación interactiva en `http://localhost:8000/docs`.

## Endpoints

### Públicos

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/products` | Lista de productos activos |
| GET | `/api/about/stats` | Stats de "Sobre Nosotros" |
| GET | `/api/about/values` | Valores del negocio |
| GET | `/api/business-info` | Configuración global (hero, contacto, redes) |
| POST | `/api/contact` | Guardar formulario de contacto |

### Admin (requieren header `X-API-Key`)

| Método | Ruta | Descripción |
|---|---|---|
| POST | `/api/admin/products` | Crear producto |
| PUT | `/api/admin/products/{id}` | Editar producto |
| DELETE | `/api/admin/products/{id}` | Desactivar producto (soft delete) |
| PUT | `/api/admin/about/stats/{id}` | Actualizar stat |
| PUT | `/api/admin/about/values/{id}` | Actualizar valor |
| PUT | `/api/admin/business-info` | Actualizar configuración del negocio |
| GET | `/api/admin/contact` | Ver mensajes recibidos |
| PATCH | `/api/admin/contact/{id}` | Actualizar estado de un mensaje |

## Estructura del proyecto

```
app/
├── main.py              # FastAPI instance, CORS, routers
├── config.py            # Variables de entorno
├── db.py                # Cliente Supabase
├── models/              # Schemas Pydantic
│   ├── product.py
│   ├── about.py
│   ├── business_info.py
│   └── contact.py
└── routers/             # Endpoints
    ├── public.py
    ├── contact.py
    └── admin.py
```

## Deploy (Railway)

1. Crear nuevo proyecto en Railway y conectar el repositorio
2. Agregar las variables de entorno (`SUPABASE_URL`, `SUPABASE_KEY`, `API_KEY`) desde el panel de Railway
3. Railway detecta el `Dockerfile` automáticamente y realiza el deploy
