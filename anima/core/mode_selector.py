# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

from typing import Optional, Dict, Any, Literal
from pydantic import BaseModel
from anima.config import AnimaConfig
from anima.core.blender import EmotionVectorC

class MistakeParameters(BaseModel):
    type: int
    id: str
    instruction: str
    injection_position: str

class QuestionParameters(BaseModel):
    type: str
    probability: float
    trigger_forced: bool

class ModeParameters(BaseModel):
    mode: Literal["immortal", "alive"]
    expression_params: Dict[str, Any]
    mistake_params: Optional[MistakeParameters] = None
    question_params: Optional[QuestionParameters] = None

class ModeSelector:
    """
    Routes EmotionVectorC through the appropriate mode pipeline.
    """
    def select(self, vector_c: EmotionVectorC, config: AnimaConfig) -> ModeParameters:
        mode = config.mode
        
        # In a real implementation, this would look up the specific YAML
        # markers for the dominant emotion in vector_c.
        expression_params = {
            "intensity": vector_c.intensity,
            "primary": vector_c.plutchik_primary,
            "warmth": vector_c.expression_markers.warmth_level
        }
        
        mistake_params = None
        if mode == "alive":
            # Probability-based mistake selection (MistakeEngine)
            # This is a placeholder for the MistakeEngine logic
            pass
            
        question_params = None
        if config.question_forcing_enabled:
            # QuestionForcing logic
            pass
            
        return ModeParameters(
            mode=mode,
            expression_params=expression_params,
            mistake_params=mistake_params,
            question_params=question_params
        )
