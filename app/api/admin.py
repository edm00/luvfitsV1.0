from fastapi import APIRouter
from app.db.mongodb import get_db
from app.db.repositories import ProductRepository

router = APIRouter(prefix="/admin", tags=["admin"])

@router.post("/refresh")
async def refresh_products():
    # Placeholder: implement refresh logic
    return {"status": "refresh started"}
