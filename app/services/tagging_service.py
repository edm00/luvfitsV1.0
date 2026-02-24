from typing import List, Tuple
import re

STYLE_TAGS = [
    "minimal", "streetwear", "formal", "casual", "cozy", "edgy", "summer", "90s", "date-night"
]
VIBE_TAGS = [
    "date-night", "casual", "90s", "minimal", "streetwear", "summer", "formal", "cozy", "edgy"
]

class TaggingService:
    @staticmethod
    def extract_tags(title: str, description: str) -> Tuple[List[str], List[str]]:
        text = f"{title} {description}".lower()
        style_tags = [tag for tag in STYLE_TAGS if tag in text]
        vibe_tags = [tag for tag in VIBE_TAGS if tag in text]
        # Fallback: simple keyword rules
        if not style_tags and "minimal" in text:
            style_tags.append("minimal")
        if not vibe_tags and "casual" in text:
            vibe_tags.append("casual")
        return style_tags, vibe_tags
