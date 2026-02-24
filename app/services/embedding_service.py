from typing import List
import numpy as np
import httpx
from typing import List

OLLAMA_EMBED_URL = "http://localhost:11434/api/embeddings"

class EmbeddingService:
    def __init__(self, model_name: str = "nomic-embed-text"):
        self.model_name = model_name

    async def embed(self, text: str) -> List[float]:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                OLLAMA_EMBED_URL,
                json={"model": self.model_name, "prompt": text}
            )
            response.raise_for_status()
            data = response.json()
            return data["embedding"]

    @staticmethod
    def cosine_similarity(vec1: List[float], vec2: List[float]) -> float:
        v1 = np.array(vec1)
        v2 = np.array(vec2)
        return float(np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2)))
