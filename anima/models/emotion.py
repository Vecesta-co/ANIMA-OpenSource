# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

from pydantic import BaseModel, Field
from typing import List, Dict, Optional

class CulturalVariant(BaseModel):
    intensity_modifier: float
    expression_style: str

class AliveModeCompatible(BaseModel):
    type1_probability: float
    type2_biases: List[str]
    type3_probability: float
    type4_probability: float

class QuestionTypes(BaseModel):
    high_level: List[str]
    low_level: List[str]
    dumbish: List[str]
    tricky: List[str]

class ExpressionMarkers(BaseModel):
    longer_sentences: bool
    shorter_sentences: bool
    metaphor_density: str
    question_frequency: str
    past_tense_preference: bool
    hedging_language: bool
    directness: str
    warmth: str
    silence_signals: List[str]
    energy_words: List[str]

class Emotion(BaseModel):
    emotion_id: str
    display_name: str
    taxonomy_parent: Optional[str] = None
    plutchik_primary: str
    plutchik_secondary: Optional[str] = None
    plutchik_intensity: float
    russell_valence: float
    russell_arousal: float
    pad_pleasure: float
    pad_arousal: float
    pad_dominance: float
    description: str
    expression_markers: ExpressionMarkers
    cultural_variants: Dict[str, CulturalVariant]
    alive_mode_compatible: AliveModeCompatible
    question_types: QuestionTypes
    generation_prompt_fragment: str
