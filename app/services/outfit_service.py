from typing import List, Dict, Any
from app.services.embedding_service import EmbeddingService
from app.db.repositories import ProductRepository
import numpy as np

COLOR_FAMILIES = {
    "neutral": ["white", "black", "grey", "beige", "cream", "tan"],
    "warm": ["red", "orange", "yellow", "brown"],
    "cool": ["blue", "green", "purple"]
}

class OutfitService:
    def __init__(self, product_repo: ProductRepository, embedding_service: EmbeddingService):
        self.product_repo = product_repo
        self.embedding_service = embedding_service

    async def generate_outfit(self, user_vibe: str) -> Dict[str, Any]:
        vibe_embedding = await self.embedding_service.embed(user_vibe)
        # Retrieve top similar products (placeholder: fetch all, filter in Python)
        products = await self.product_repo.list_products(limit=500)
        # Score products by similarity
        for p in products:
            p["similarity"] = self.embedding_service.cosine_similarity(vibe_embedding, p["embedding_vector"])
        # Group by category
        grouped = {cat: [] for cat in ["top", "bottom", "accessory", "shoe"]}
        for p in products:
            if p["category_internal"] in grouped:
                grouped[p["category_internal"]].append(p)
        # Select best from each category
        outfit = {}
        for cat in grouped:
            if grouped[cat]:
                outfit[cat] = max(grouped[cat], key=lambda x: x["similarity"])
            else:
                outfit[cat] = None
        # Score outfit
        score = self.score_outfit(outfit, user_vibe)
        return {"outfit": outfit, "score": score}

    def score_outfit(self, outfit: Dict[str, Any], user_vibe: str) -> float:
        # Weighted score: semantic_similarity, style_tag_overlap, color_harmony, category_balance, availability
        weights = {
            "semantic_similarity": 0.4,
            "style_tag_overlap": 0.2,
            "color_harmony": 0.2,
            "category_balance": 0.1,
            "availability": 0.1
        }
        # Semantic similarity (mean)
        similarities = [o["similarity"] for o in outfit.values() if o]
        semantic_similarity = float(np.mean(similarities)) if similarities else 0.0
        # Style tag overlap
        user_tags = set(user_vibe.lower().split())
        style_tags = set()
        for o in outfit.values():
            if o:
                style_tags.update(o.get("style_tags", []))
        style_tag_overlap = len(user_tags & style_tags) / (len(user_tags) + 1e-5)
        # Color harmony (simple: avoid clashing families)
        colors = [o["color"] for o in outfit.values() if o]
        color_harmony = 1.0 if self.is_color_harmonious(colors) else 0.0
        # Category balance
        category_balance = sum(1 for o in outfit.values() if o) / 4.0
        # Availability
        availability = sum(1 for o in outfit.values() if o and o["availability"]) / 4.0
        # Weighted sum
        score = (
            weights["semantic_similarity"] * semantic_similarity +
            weights["style_tag_overlap"] * style_tag_overlap +
            weights["color_harmony"] * color_harmony +
            weights["category_balance"] * category_balance +
            weights["availability"] * availability
        )
        return score

    def is_color_harmonious(self, colors: List[str]) -> bool:
        families = set()
        for color in colors:
            for fam, fam_colors in COLOR_FAMILIES.items():
                if color.lower() in fam_colors:
                    families.add(fam)
        return len(families) <= 2  # Prefer max 2 families
