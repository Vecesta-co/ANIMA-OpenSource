# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

from typing import Dict, Any
from anima.core.blender import EmotionVectorC

class ImmortalEmotionsMode:
    """
    Mode 1: IMMORTAL EMOTIONS.
    Generates emotionally vivid, deep, contextually correct output without mistakes.
    """
    def get_expression_params(self, vector_c: EmotionVectorC) -> Dict[str, Any]:
        return {
            "sentence_length_modifier": "long" if vector_c.intensity > 0.6 else "normal",
            "metaphor_density": "high" if vector_c.intensity > 0.8 else "moderate",
            "hedging_probability": 0.05,
            "pause_signals": vector_c.pad_coords.arousal < -0.4,
            "warmth_level": vector_c.expression_markers.warmth_level,
            "energy_level": vector_c.expression_markers.energy_level
        }

    def build_emotion_instruction(self, vector_c: EmotionVectorC, emotion_def: Any) -> str:
        # Use the literary fragment from the YAML
        return f"""
        INHABIT THIS STATE:
        {emotion_def.generation_prompt_fragment}
        
        Linguistic Markers: {vector_c.expression_markers.model_dump()}
        """
