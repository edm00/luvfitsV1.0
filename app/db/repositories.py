from typing import Any, Dict, List, Optional
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.models.schemas import Product, Outfit
from datetime import datetime

PRODUCTS_COLLECTION = "products"
OUTFITS_COLLECTION = "outfits"

class ProductRepository:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db[PRODUCTS_COLLECTION]

    async def insert_product(self, product: Product) -> str:
        doc = product.dict()
        result = await self.collection.insert_one(doc)
        return str(result.inserted_id)

    async def get_product(self, product_id: str) -> Optional[Dict[str, Any]]:
        return await self.collection.find_one({"id": product_id})

    async def list_products(self, filter: Dict[str, Any] = {}, limit: int = 100) -> List[Dict[str, Any]]:
        cursor = self.collection.find(filter).limit(limit)
        return await cursor.to_list(length=limit)

    async def update_product(self, product_id: str, update: Dict[str, Any]) -> bool:
        result = await self.collection.update_one({"id": product_id}, {"$set": update})
        return result.modified_count > 0

    async def create_indexes(self):
        await self.collection.create_index("category_internal")
        await self.collection.create_index("store")
        await self.collection.create_index("price")
        await self.collection.create_index("vibe_tags")
        await self.collection.create_index([("embedding_vector", "text")])  # Placeholder for vector index

class OutfitRepository:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db[OUTFITS_COLLECTION]

    async def insert_outfit(self, outfit: Outfit) -> str:
        doc = outfit.dict()
        result = await self.collection.insert_one(doc)
        return str(result.inserted_id)

    async def get_outfit(self, outfit_id: str) -> Optional[Dict[str, Any]]:
        return await self.collection.find_one({"id": outfit_id})

    async def list_outfits(self, filter: Dict[str, Any] = {}, limit: int = 100) -> List[Dict[str, Any]]:
        cursor = self.collection.find(filter).limit(limit)
        return await cursor.to_list(length=limit)
