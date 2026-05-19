# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

import structlog
from typing import List, Dict, Any, Optional
from functools import lru_cache
from anima.config import settings
from anima.models.emotion import Emotion
from anima.models.situation import Situation
from anima.registry.vector_store import AnimaVectorStore
from anima.registry.loader import RegistryLoader

logger = structlog.get_logger(__name__)

class AnimaEmotionRegistry:
    """
    AER (Anima Emotion Registry): The interface to the Soul Files.
    Handles semantic retrieval and caching of emotional/situational data.
    """
    def __init__(self):
        self.vector_store = AnimaVectorStore()
        self.loader = RegistryLoader(settings.registry_path)
        self._emotions_cache: Dict[str, Emotion] = {}
        self._situations_cache: Dict[str, Situation] = {}

    def load_all(self):
        """Initializes the vector store with all YAML files."""
        logger.info("Initializing ANIMA-OS Registry...", owner="Vecêstá.co")
        emotions = self.loader.load_emotions()
        for e in emotions:
            self._emotions_cache[e.emotion_id] = e
            self.vector_store.upsert_emotion(
                e.emotion_id, 
                f"{e.display_name} {e.description} {e.generation_prompt_fragment}",
                e.model_dump()
            )
            
        situations = self.loader.load_situations()
        for s in situations:
            self._situations_cache[s.situation_id] = s
            self.vector_store.upsert_situation(
                s.situation_id,
                f"{s.description} {' '.join(s.embedding_tags)}",
                s.model_dump()
            )
        logger.info("Registry ingestion complete.", emotions=len(emotions), situations=len(situations))

    @lru_cache(maxsize=500)
    def get_emotion(self, emotion_id: str) -> Optional[Emotion]:
        return self._emotions_cache.get(emotion_id)

    def search_emotions_by_embedding(self, query: str, top_k: int = 10) -> List[Emotion]:
        results = self.vector_store.query_emotions(query, n_results=top_k)
        found = []
        if 'ids' in results and results['ids']:
            for eid in results['ids'][0]:
                if eid in self._emotions_cache:
                    found.append(self._emotions_cache[eid])
        return found

    def search_situations_by_embedding(self, query: str, top_k: int = 15) -> List[Situation]:
        results = self.vector_store.query_situations(query, n_results=top_k)
        found = []
        if 'ids' in results and results['ids']:
            for sid in results['ids'][0]:
                if sid in self._situations_cache:
                    found.append(self._situations_cache[sid])
        return found

    def stats(self) -> Dict[str, int]:
        return {
            "emotions": len(self._emotions_cache),
            "situations": len(self._situations_cache),
            "cultures": 1 # Baseline en_western
        }

    async def search_emotions_by_embedding_async(self, query: str, top_k: int = 10) -> List[Emotion]:
        import asyncio
        return await asyncio.to_thread(self.search_emotions_by_embedding, query, top_k)

    async def search_situations_by_embedding_async(self, query: str, top_k: int = 15) -> List[Situation]:
        import asyncio
        return await asyncio.to_thread(self.search_situations_by_embedding, query, top_k)
