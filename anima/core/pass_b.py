# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

from typing import List, Optional, Dict, Any
from pydantic import BaseModel
from anima.core.emotion_state import PADVector, EmotionalState
from anima.core.preprocessor import PreprocessorOutput

class EmotionVectorB(BaseModel):
    pad_coords: PADVector
    plutchik_primary: str
    plutchik_secondary: Optional[str] = None
    intensity: float
    situation_ids: List[str]
    cultural_modifiers: Dict[str, Any]
    contextual_weight: float
    carries_forward: int
    confidence: float
    raw_analysis: str

class PassBEngine:
    """
    Pass-B: Context-aware emotion analysis.
    Evaluates the conversation history, cultural profile, and EST.
    """
    def __init__(self, adapter: Any):
        self.adapter = adapter

    async def analyze(self, preprocessed: PreprocessorOutput, aer: Any, est: EmotionalState) -> EmotionVectorB:
        # 1. Retrieve top-15 situations
        retrieved_situations = await aer.search_situations_by_embedding_async(preprocessed.text, top_k=15)
        
        # 2. Build analysis prompt
        situations_text = "\n".join([f"- {s.situation_id}: {s.description}" for s in retrieved_situations])
        history_text = "\n".join([f"{t['role']}: {t['content']}" for t in preprocessed.conversation_context])
        
        prompt = f"""
        ROLE: ANIMA-OS Context Analyst. 
        TASK: Analyze the emotional context and situation of the interaction.
        
        CONVERSATION HISTORY:
        {history_text}
        
        CURRENT USER TEXT:
        "{preprocessed.text}"
        
        CULTURAL PROFILE: {preprocessed.cultural_profile}
        PREVIOUS EMOTIONAL STATE: {est.get_emotional_summary()} (P={est.pleasure:.2f}, A={est.arousal:.2f}, D={est.dominance:.2f})
        
        RELEVANT SITUATIONS:
        {situations_text}
        
        Return a JSON object:
        {{
            "p": float, "a": float, "d": float,
            "primary": "str", "secondary": "str|null",
            "intensity": float, "situation_ids": ["id1"],
            "cultural_mods": {{}}, "weight": float, 
            "carries_forward": int, "confidence": float, "reasoning": "str"
        }}
        """
        
        # 3. Call analysis model
        result = await self.adapter.chat_json(prompt, preprocessed.text)
        
        # 4. Parse to EmotionVectorB
        return EmotionVectorB(
            pad_coords=PADVector(pleasure=result['p'], arousal=result['a'], dominance=result['d']),
            plutchik_primary=result['primary'],
            plutchik_secondary=result.get('secondary'),
            intensity=result['intensity'],
            situation_ids=result['situation_ids'],
            cultural_modifiers=result['cultural_mods'],
            contextual_weight=result['weight'],
            carries_forward=result['carries_forward'],
            confidence=result['confidence'],
            raw_analysis=result['reasoning']
        )
