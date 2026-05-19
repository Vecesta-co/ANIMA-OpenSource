# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

import random
from typing import Optional, List, Dict, Any
from pydantic import BaseModel

class MistakeInstance(BaseModel):
    id: str
    type: int
    pattern: str
    example: str
    instruction: str

class MistakeSelection(BaseModel):
    type: int
    instance: MistakeInstance
    injection_position: str
    instruction: str

class MistakeEngine:
    """
    Core of Alive Mode. Selects and injects deliberate imperfections.
    """
    def __init__(self, catalog: Any):
        self.catalog = catalog

    def select_mistake(self, vector_c: Any, safety_rules: Any, 
                       session_history: List[str]) -> Optional[MistakeSelection]:
        
        # 1. Compute probabilities based on emotional intensity and state
        if random.random() > 0.35: # Base probability from manifesto
            return None
            
        # 2. Select Type (1, 2, 3, or 4)
        m_type = self.select_type(vector_c)
        
        # 3. Select Instance from catalog
        instance = self.select_instance(m_type, vector_c.plutchik_primary)
        
        if not instance:
            return None
            
        # 4. Final selection object
        return MistakeSelection(
            type=m_type,
            instance=instance,
            injection_position="mid", # Simplified
            instruction=instance.instruction
        )

    def select_type(self, vector_c: Any) -> int:
        # High arousal favors Type 3 (Surges)
        if vector_c.pad_coords.arousal > 0.7:
            return 3
        # High pleasure/optimism favors Type 2 (Biases)
        if vector_c.pad_coords.pleasure > 0.7:
            return 2
        # Otherwise Type 1 (Micro-slips) or Type 4 (Charming Errors)
        return random.choice([1, 4])

    def select_instance(self, m_type: int, emotion: str) -> Optional[MistakeInstance]:
        # In a real implementation, this would pull from YAML catalogs
        return MistakeInstance(
            id="hesitation_1",
            type=1,
            pattern="I... well",
            example="I... well, actually, I think...",
            instruction="Insert a brief hesitation or self-correction in the first sentence."
        )
