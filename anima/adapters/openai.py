# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

import json
from typing import List, Dict, Any, Optional
from openai import AsyncOpenAI
from anima.config import settings

class OpenAIAdapter:
    """
    OpenAI Implementation for ANIMA-OS.
    Handles chat completions and structured JSON output.
    """
    def __init__(self, model: str = None):
        self.client = AsyncOpenAI(api_key=settings.openai_api_key)
        self.model = model or settings.generation_model

    async def chat(self, system_prompt: str, user_input: str, temperature: float = 0.7) -> str:
        response = await self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_input}
            ],
            temperature=temperature
        )
        return response.choices[0].message.content

    async def chat_json(self, system_prompt: str, user_input: str) -> Dict[str, Any]:
        response = await self.client.chat.completions.create(
            model=settings.analysis_model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_input}
            ],
            response_format={"type": "json_object"}
        content = response.choices[0].message.content
        try:
            return json.loads(content)
        except json.JSONDecodeError:
            # Safe fallback on invalid format or content filtering
            return {
                "p": 0.0, "a": 0.0, "d": 0.0, "primary": "neutral", "intensity": 0.0,
                "ids": [], "situation_ids": [], "confidence": 0.0, "reasoning": "Fallback due to JSON decode error.",
                "cultural_mods": {}, "weight": 0.0, "carries_forward": 0
            }

    async def embed(self, text: str) -> List[float]:
        response = await self.client.embeddings.create(
            model="text-embedding-3-small",
            input=text
        )
        return response.data[0].embedding
