from fastapi import APIRouter, HTTPException, Security, Depends
from fastapi.security.api_key import APIKeyHeader
from typing import Optional
from app.db import supabase
from app.config import settings
from app.models.product import ProductCreate, ProductUpdate
from app.models.about import AboutStatUpdate, AboutValueUpdate
from app.models.business_info import BusinessInfoUpdate
from app.models.contact import ContactStatusUpdate

router = APIRouter(prefix="/api/admin")

api_key_header = APIKeyHeader(name="X-API-Key")


def verify_api_key(api_key: str = Security(api_key_header)):
    if api_key != settings.api_key:
        raise HTTPException(status_code=403, detail="API key inválida")


# --- Productos ---

@router.post("/products", dependencies=[Depends(verify_api_key)], status_code=201)
def create_product(data: ProductCreate):
    response = supabase.table("products").insert(data.model_dump()).execute()
    return response.data[0]


@router.put("/products/{product_id}", dependencies=[Depends(verify_api_key)])
def update_product(product_id: str, data: ProductUpdate):
    response = supabase.table("products").update(data.model_dump(exclude_none=True)).eq("id", product_id).execute()
    return response.data[0]


@router.delete("/products/{product_id}", dependencies=[Depends(verify_api_key)])
def delete_product(product_id: str):
    supabase.table("products").update({"is_active": False}).eq("id", product_id).execute()
    return {"message": "Producto desactivado"}


# --- About ---

@router.put("/about/stats/{stat_id}", dependencies=[Depends(verify_api_key)])
def update_stat(stat_id: str, data: AboutStatUpdate):
    response = supabase.table("about_stats").update(data.model_dump()).eq("id", stat_id).execute()
    return response.data[0]


@router.put("/about/values/{value_id}", dependencies=[Depends(verify_api_key)])
def update_value(value_id: str, data: AboutValueUpdate):
    response = supabase.table("about_values").update(data.model_dump()).eq("id", value_id).execute()
    return response.data[0]


# --- Business info ---

@router.put("/business-info", dependencies=[Depends(verify_api_key)])
def update_business_info(data: BusinessInfoUpdate):
    response = supabase.table("business_info").update(data.model_dump(exclude_none=True)).execute()
    return response.data[0]


# --- Contact submissions ---

@router.get("/contact", dependencies=[Depends(verify_api_key)])
def get_contact_submissions(status: Optional[str] = None):
    query = supabase.table("contact_submissions").select("*").order("created_at", desc=True)
    if status:
        query = query.eq("status", status)
    return query.execute().data


@router.patch("/contact/{submission_id}", dependencies=[Depends(verify_api_key)])
def update_contact_status(submission_id: str, data: ContactStatusUpdate):
    response = supabase.table("contact_submissions").update(data.model_dump()).eq("id", submission_id).execute()
    return response.data[0]
