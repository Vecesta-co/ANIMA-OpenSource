# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

import json
from typing import Dict, Any
from openai import AsyncOpenAI
from anima.adapters.base import LLMAdapter
from anima.config import settings

class OpenAIAdapter(LLMAdapter):
    def __init__(self, model: str = settings.LLM_MODEL_IMMORTAL):
        self.client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = model

    async def generate(self, system_prompt: str, user_input: str, temperature: float = 0.7) -> str:
        response = await self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_input}
            ],
            temperature=temperature
        )
        return response.choices[0].message.content

    async def analyze_emotion(self, text: str) -> Dict[str, Any]:
        """
        Pass-A: Analysis Pass. 
        Extracts PAD, identified emotions, and situational context.
        """
        analysis_prompt = """
        Analyze the following text for emotional content. 
        Return a JSON object with:
        - "p": Pleasure (-1.0 to 1.0)
        - "a": Arousal (-1.0 to 1.0)
        - "d": Dominance (-1.0 to 1.0)
        - "primary_emotion": String
        - "secondary_emotion": Optional String
        - "detected_situations": List of Strings
        - "intensity": 0.0 to 1.0
        """
        response = await self.client.chat.completions.create(
            model=settings.LLM_MODEL_IMMORTAL, # Faster model for analysis
            messages=[
                {"role": "system", "content": analysis_prompt},
                {"role": "user", "content": text}
            ],
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content)
