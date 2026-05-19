# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

from typing import Optional, Dict, Any
from anima.config import AnimaConfig
from anima.core.blender import EmotionVectorC
from anima.modes.immortal import ImmortalEmotionsMode
from anima.modes.mistake_engine import MistakeEngine

class AliveModeCoordinator:
    """
    Mode 2: ALIVE MODE.
    Coordinates Immortal logic with the Mistake Engine.
    """
    def __init__(self, mistake_engine: MistakeEngine):
        self.immortal = ImmortalEmotionsMode()
        self.mistake_engine = mistake_engine

    def get_parameters(self, vector_c: EmotionVectorC, config: AnimaConfig, 
                       history: list) -> Dict[str, Any]:
        
        # 1. Start with high-resolution emotional expression (Immortal)
        params = self.immortal.get_expression_params(vector_c)
        
        # 2. Add deliberate imperfections (Mistake Engine)
        mistake = self.mistake_engine.select_mistake(vector_c, None, history)
        
        return {
            "expression_params": params,
            "mistake_params": mistake
        }
