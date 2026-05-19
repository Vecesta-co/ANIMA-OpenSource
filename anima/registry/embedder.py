# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

from typing import List
from anima.config import settings

class AnimaEmbedder:
    """
    Handles text embeddings for semantic retrieval.
    Falls back to provider API embeddings.
    """
    def __init__(self, adapter: Any = None):
        self.adapter = adapter

    async def embed(self, text: str) -> List[float]:
        """Generates embedding for a single text string."""
        if self.adapter and hasattr(self.adapter, 'embed'):
            return await self.adapter.embed(text)
        
        # Mock embedding for local development without adapter
        return [0.0] * 1536

    async def embed_batch(self, texts: List[str]) -> List[List[float]]:
        """Generates embeddings for a list of texts."""
        return [await self.embed(t) for t in texts]
