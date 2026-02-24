import asyncio
from app.db.mongodb import get_db
from app.db.repositories import ProductRepository
from datetime import datetime

async def refresh_products():
    db = get_db()
    repo = ProductRepository(db)
    products = await repo.list_products(limit=10000)
    for product in products:
        # Placeholder: simulate checking product page
        # In production, fetch product_url and update price/availability
        product_id = product["id"]
        update = {
            "last_checked_at": datetime.utcnow(),
            # "price": new_price,
            # "availability": new_availability,
        }
        await repo.update_product(product_id, update)

if __name__ == "__main__":
    asyncio.run(refresh_products())
