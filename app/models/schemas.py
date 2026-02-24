from datetime import datetime
from typing import List, Optional, Literal
from uuid import uuid4
from pydantic import BaseModel, Field

# Product Schema
class Product(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    title: str
    brand: str
    store: str
    price: float
    currency: str
    color: str
    description: str
    image_url: str
    product_url: str
    availability: bool
    category_internal: Literal['top', 'bottom', 'accessory', 'shoe']
    google_taxonomy: str
    style_tags: List[str]
    vibe_tags: List[str]
    embedding_vector: List[float]
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    last_checked_at: datetime = Field(default_factory=datetime.utcnow)

# Outfit Schema
class Outfit(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    top: str  # Product ID
    bottom: str  # Product ID
    accessory: str  # Product ID
    shoe: str  # Product ID
    vibe: str
    score: float
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

# Indexing requirements will be handled in the DB layer (MongoDB/PostgreSQL)
