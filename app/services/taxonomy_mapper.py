from typing import Dict
import re

GOOGLE_TAXONOMY = {
    "Apparel & Accessories > Clothing > Shirts & Tops": "top",
    "Apparel & Accessories > Clothing > Pants": "bottom",
    "Apparel & Accessories > Shoes": "shoe",
    "Apparel & Accessories > Jewelry": "accessory",
    # ... add more mappings as needed
}

class TaxonomyMapper:
    @staticmethod
    def map_taxonomy(title: str, description: str) -> str:
        text = f"{title} {description}".lower()
        if re.search(r"shirt|top|blouse|tee", text):
            return "Apparel & Accessories > Clothing > Shirts & Tops"
        if re.search(r"pant|jean|trouser|short", text):
            return "Apparel & Accessories > Clothing > Pants"
        if re.search(r"shoe|sneaker|boot|heel", text):
            return "Apparel & Accessories > Shoes"
        if re.search(r"bracelet|necklace|ring|watch|bag|hat", text):
            return "Apparel & Accessories > Jewelry"
        return "Apparel & Accessories > Clothing"

    @staticmethod
    def map_internal_category(google_taxonomy: str) -> str:
        return GOOGLE_TAXONOMY.get(google_taxonomy, "accessory")
