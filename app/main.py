from fastapi import FastAPI
from app.db.mongodb import get_db
from app.db.repositories import ProductRepository, OutfitRepository

app = FastAPI(title="Fashion Outfit Generator API")

@app.on_event("startup")
async def startup_event():
    db = get_db()
    await ProductRepository(db).create_indexes()

from app.api import products, outfits, admin
app.include_router(products.router)
app.include_router(outfits.router)
app.include_router(admin.router)
