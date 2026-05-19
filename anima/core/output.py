# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

from typing import Optional, Dict, Any
from pydantic import BaseModel
from anima.config import AnimaConfig
from anima.core.generator import AnimaOutput
from anima.core.emotion_state import EmotionalStateManager

class FinalOutput(BaseModel):
    text: str
    metadata: Optional[Dict[str, Any]] = None

class AnimaOutputProcessor:
    """
    Final output delivery and EST update.
    """
    def process(self, anima_output: AnimaOutput, est_manager: EmotionalStateManager, 
                session_id: str, config: AnimaConfig) -> FinalOutput:
        
        # 1. Update EST with the latest PAD coords and decay
        state = est_manager.get(session_id)
        state.update(
            anima_output.pad_coords['pleasure'],
            anima_output.pad_coords['arousal'],
            anima_output.pad_coords['dominance'],
            config.est_decay_rate
        )
        est_manager.save(session_id, state)
        
        # 2. Construct final response
        metadata = None
        if config.emit_emotion_metadata:
            metadata = anima_output.model_dump()
            
        return FinalOutput(
            text=anima_output.text,
            metadata=metadata
        )
