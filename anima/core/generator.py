# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

from typing import Optional, Dict, Any
from pydantic import BaseModel
from anima.config import AnimaConfig
from anima.core.mode_selector import ModeParameters

class EmotionMetadata(BaseModel):
    primary: str
    intensity: float
    p: float
    a: float
    d: float

class AnimaOutput(BaseModel):
    text: str
    emotion_metadata: EmotionMetadata
    session_id: str
    mode: str
    echo_alpha: float
    echo_beta: float
    pad_coords: Dict[str, float]
    plutchik_primary: str
    intensity: float
    mistake_applied: Optional[str] = None
    question_appended: bool = False
    question_type: Optional[str] = None
    generation_latency_ms: int = 0

class AnimaGenerator:
    """
    The Output-C generation engine.
    Infuses the response with literary emotional depth.
    """
    def __init__(self, adapter: Any):
        self.adapter = adapter

    async def generate(self, original_text: str, mode_params: ModeParameters, 
                       vector_c: Any, config: AnimaConfig, session_id: str) -> AnimaOutput:
        
        system_prompt = self.build_system_prompt(mode_params, vector_c)
        
        # In a real implementation, we would time this
        response_text = await self.adapter.chat(system_prompt, original_text)
        
        return AnimaOutput(
            text=response_text,
            emotion_metadata=EmotionMetadata(
                primary=vector_c.plutchik_primary,
                intensity=vector_c.intensity,
                p=vector_c.pad_coords.pleasure,
                a=vector_c.pad_coords.arousal,
                d=vector_c.pad_coords.dominance
            ),
            session_id=session_id,
            mode=mode_params.mode,
            echo_alpha=vector_c.echo_alpha,
            echo_beta=vector_c.echo_beta,
            pad_coords=vector_c.pad_coords.model_dump(),
            plutchik_primary=vector_c.plutchik_primary,
            intensity=vector_c.intensity,
            generation_latency_ms=0 # Placeholder
        )

    def build_system_prompt(self, mode_params: ModeParameters, vector_c: Any) -> str:
        # This is where the Soul File fragment is injected
        # For now, we use a generic instruction based on the emotion
        fragment = "Inhabit the state of " + vector_c.plutchik_primary
        
        prompt = f"""
        IDENTITY: ANIMA-OS. Owned by Vecêstá.co.
        MODE: {mode_params.mode.upper()}
        
        EMOTIONAL INSTRUCTION:
        {fragment}
        
        EXPRESSION MARKERS:
        - Warmth: {vector_c.expression_markers.warmth_level}
        - Energy: {vector_c.expression_markers.energy_level}
        - Metaphor Density: {vector_c.expression_markers.metaphor_density}
        
        ECHO Ratio™ is active (α={vector_c.echo_alpha}, β={vector_c.echo_beta}).
        Prioritize emotional depth and literary resonance over clinical fluency.
        """
        
        if mode_params.mistake_params:
            prompt += f"\nALIVE MODE MISTAKE: {mode_params.mistake_params.instruction}"
            
        return prompt
