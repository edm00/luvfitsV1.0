from fastapi import APIRouter, Depends
from app.db.mongodb import get_db
from app.db.repositories import ProductRepository
from app.models.schemas import Product
from typing import List

router = APIRouter(prefix="/products", tags=["products"])

@router.get("/", response_model=List[Product])
async def list_products(limit: int = 100):
    db = get_db()
    repo = ProductRepository(db)
    return await repo.list_products(limit=limit)
