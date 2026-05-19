# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

from abc import ABC, abstractmethod
from typing import List, Dict, Any

class LLMAdapter(ABC):
    @abstractmethod
    async def generate(self, system_prompt: str, user_input: str, temperature: float = 0.7) -> str:
        pass

    @abstractmethod
    async def analyze_emotion(self, text: str) -> Dict[str, Any]:
        """Specific pass to extract emotional markers and context."""
        pass
