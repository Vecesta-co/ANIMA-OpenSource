# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

from typing import List, Optional, Dict, Any
from pydantic import BaseModel
from anima.core.emotion_state import PADVector

class EmotionVectorA(BaseModel):
    pad_coords: PADVector
    plutchik_primary: str
    plutchik_secondary: Optional[str] = None
    intensity: float
    emotion_ids: List[str]
    confidence: float
    raw_analysis: str

class PassAEngine:
    """
    Pass-A: Text-only emotion analysis.
    Evaluates the literal content of the message.
    """
    def __init__(self, adapter: Any):
        self.adapter = adapter

    async def analyze(self, text: str, aer: Any) -> EmotionVectorA:
        # 1. Embed text (via registry/vector_store)
        # 2. Retrieve top-10 emotions
        retrieved_emotions = await aer.search_emotions_by_embedding_async(text, top_k=10)
        
        # 3. Build analysis prompt
        defs_text = "\n".join([f"- {e.emotion_id}: {e.description}" for e in retrieved_emotions])
        
        prompt = f"""
        ROLE: ANIMA-OS Affective Analyst. 
        TASK: Analyze the literal emotional content of the user's text.
        
        RELEVANT EMOTION DEFINITIONS:
        {defs_text}
        
        TEXT TO ANALYZE:
        "{text}"
        
        Return a JSON object:
        {{
            "p": float, "a": float, "d": float,
            "primary": "str", "secondary": "str|null",
            "intensity": float, "ids": ["id1", "id2"],
            "confidence": float, "reasoning": "str"
        }}
        """
        
        # 4. Call analysis model (fast)
        result = await self.adapter.chat_json(prompt, text)
        
        # 5. Parse to EmotionVectorA
        return EmotionVectorA(
            pad_coords=PADVector(pleasure=result['p'], arousal=result['a'], dominance=result['d']),
            plutchik_primary=result['primary'],
            plutchik_secondary=result.get('secondary'),
            intensity=result['intensity'],
            emotion_ids=result['ids'],
            confidence=result['confidence'],
            raw_analysis=result['reasoning']
        )
