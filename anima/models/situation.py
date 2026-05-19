# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

from pydantic import BaseModel
from typing import List, Optional

class ExpressionAdjustments(BaseModel):
    warmth_boost: float
    directness_reduction: float
    energy_reduction: float
    question_type: str

class AliveModeTrigger(BaseModel):
    type1_probability: float
    type3_probability: float
    type4_probability: float
    trigger: str

class Situation(BaseModel):
    situation_id: str
    description: str
    context_trigger: str
    dominant_emotions: List[str]
    context_weight: float
    carries_forward_turns: int
    expression_adjustments: ExpressionAdjustments
    alive_mode: AliveModeTrigger
    embedding_tags: List[str]
