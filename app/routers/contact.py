from fastapi import APIRouter
from app.db import supabase
from app.models.contact import ContactCreate

router = APIRouter(prefix="/api")


@router.post("/contact", status_code=201)
def submit_contact(data: ContactCreate):
    supabase.table("contact_submissions").insert(data.model_dump()).execute()
    return {"message": "Mensaje recibido"}
