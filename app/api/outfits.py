from fastapi import APIRouter, Query
from app.db.mongodb import get_db
from app.db.repositories import OutfitRepository, ProductRepository
from app.models.schemas import Outfit
from app.services.embedding_service import EmbeddingService
from app.services.outfit_service import OutfitService
from typing import Any

router = APIRouter(prefix="/outfits", tags=["outfits"])

@router.get("/search")
async def search_outfits(vibe: str = Query(...)) -> Any:
    db = get_db()
    product_repo = ProductRepository(db)
    embedding_service = EmbeddingService()
    outfit_service = OutfitService(product_repo, embedding_service)
    result = await outfit_service.generate_outfit(vibe)
    return result

@router.get("/{outfit_id}", response_model=Outfit)
async def get_outfit(outfit_id: str):
    db = get_db()
    repo = OutfitRepository(db)
    return await repo.get_outfit(outfit_id)
