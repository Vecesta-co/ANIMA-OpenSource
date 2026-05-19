# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

from typing import Optional, Dict, Any
from pydantic import BaseModel
from anima.config import AnimaConfig
from anima.core.emotion_state import PADVector
from anima.core.pass_a import EmotionVectorA
from anima.core.pass_b import EmotionVectorB

class ExpressionMarkers(BaseModel):
    sentence_length_modifier: str = "normal"
    metaphor_density: str = "moderate"
    hedging_probability: float = 0.1
    pause_signals: bool = False
    emotional_intensity_scalar: float = 1.0
    warmth_level: str = "moderate"
    directness_level: str = "moderate"
    energy_level: str = "moderate"

class EmotionVectorC(BaseModel):
    pad_coords: PADVector
    plutchik_primary: str
    plutchik_secondary: Optional[str] = None
    intensity: float
    expression_markers: ExpressionMarkers
    echo_alpha: float
    echo_beta: float
    source_a: EmotionVectorA
    source_b: EmotionVectorB

class ECHOBlender:
    """
    Implements the ECHO Ratio™ blending of Pass-A and Pass-B.
    α (Literal/Pass-A) + β (Contextual/Pass-B) = 1.0
    """
    def blend(self, vector_a: EmotionVectorA, vector_b: EmotionVectorB, config: AnimaConfig) -> EmotionVectorC:
        alpha, beta = config.get_echo_weights()
        
        # Weighted vector interpolation in PAD space
        blended_pad = self.interpolate_pad(vector_a.pad_coords, vector_b.pad_coords, alpha, beta)
        
        # Resolve dominant plutchik based on highest confidence and weights
        primary = self.resolve_plutchik(vector_a.plutchik_primary, vector_b.plutchik_primary, alpha, beta)
        
        # Log the application of the ratio
        # print(f"ECHO Ratio™ applied: α={alpha}, β={beta} | Vecêstá.co ANIMA-OS")
        
        # Derive expression markers from the blended intensity and primary emotion
        markers = self._derive_expression_markers(blended_pad, primary)
        
        return EmotionVectorC(
            pad_coords=blended_pad,
            plutchik_primary=primary,
            plutchik_secondary=vector_b.plutchik_secondary,
            intensity=self.compute_intensity(blended_pad),
            expression_markers=markers,
            echo_alpha=alpha,
            echo_beta=beta,
            source_a=vector_a,
            source_b=vector_b
        )

    def interpolate_pad(self, pad_a: PADVector, pad_b: PADVector, alpha: float, beta: float) -> PADVector:
        return PADVector(
            pleasure=(pad_a.pleasure * alpha) + (pad_b.pleasure * beta),
            arousal=(pad_a.arousal * alpha) + (pad_b.arousal * beta),
            dominance=(pad_a.dominance * alpha) + (pad_b.dominance * beta)
        )

    def resolve_plutchik(self, primary_a: str, primary_b: str, alpha: float, beta: float) -> str:
        # Heavily favors the contextual pass (beta) as per manifesto
        return primary_b if beta > alpha else primary_a

    def compute_intensity(self, pad: PADVector) -> float:
        import math
        return math.sqrt(pad.pleasure**2 + pad.arousal**2 + pad.dominance**2)

    def _derive_expression_markers(self, pad: PADVector, primary: str) -> ExpressionMarkers:
        # Logic to map PAD values to linguistic markers
        markers = ExpressionMarkers()
        if pad.arousal > 0.5: markers.energy_level = "high"
        elif pad.arousal < -0.5: markers.energy_level = "low"
        
        if pad.pleasure > 0.5: markers.warmth_level = "high"
        elif pad.pleasure < -0.5: markers.warmth_level = "low"
        
        return markers
