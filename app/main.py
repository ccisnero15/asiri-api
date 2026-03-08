from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import public, contact, admin

app = FastAPI(title="Asiri API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # TODO: restringir al dominio de producción en Vercel
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
    allow_headers=["*"],
)

app.include_router(public.router)
app.include_router(contact.router)
app.include_router(admin.router)
