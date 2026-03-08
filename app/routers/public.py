from fastapi import APIRouter, HTTPException
from app.db import supabase

router = APIRouter(prefix="/api")


@router.get("/products")
def get_products():
    response = supabase.table("products").select("*").eq("is_active", True).order("sort_order").execute()
    return response.data


@router.get("/about/stats")
def get_about_stats():
    response = supabase.table("about_stats").select("*").order("sort_order").execute()
    return response.data


@router.get("/about/values")
def get_about_values():
    response = supabase.table("about_values").select("*").order("sort_order").execute()
    return response.data


@router.get("/business-info")
def get_business_info():
    response = supabase.table("business_info").select("*").execute()
    if not response.data:
        raise HTTPException(status_code=404, detail="Business info not configured")
    return response.data[0]
