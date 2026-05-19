# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

import httpx
import json
from typing import List, Dict, Any
from anima.config import settings

class OllamaAdapter:
    """
    Local Ollama Implementation for ANIMA-OS.
    """
    def __init__(self, model: str = "llama3"):
        self.base_url = settings.ollama_url
        self.model = model

    async def chat(self, system_prompt: str, user_input: str, temperature: float = 0.7) -> str:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{self.base_url}/api/chat",
                json={
                    "model": self.model,
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_input}
                    ],
                    "stream": False,
                    "options": {"temperature": temperature}
                }
            )
            return response.json()['message']['content']

    async def chat_json(self, system_prompt: str, user_input: str) -> Dict[str, Any]:
        # Ollama llama3 handles JSON reasonably well with format="json"
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{self.base_url}/api/chat",
                json={
                    "model": self.model,
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_input}
                    ],
                    "stream": False,
                    "format": "json"
                }
            content = response.json()['message']['content']
            try:
                return json.loads(content)
            except json.JSONDecodeError:
                return {
                    "p": 0.0, "a": 0.0, "d": 0.0, "primary": "neutral", "intensity": 0.0,
                    "ids": [], "situation_ids": [], "confidence": 0.0, "reasoning": "Fallback due to JSON decode error.",
                    "cultural_mods": {}, "weight": 0.0, "carries_forward": 0
                }
