# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

import random
from typing import List, Dict, Optional
from anima.config import AnimaConfig

class QuestionForcingModule:
    """
    Decides whether to append a question based on emotional state and history.
    """
    def should_ask(self, vector_c: Any, history: List[Dict], config: AnimaConfig) -> bool:
        if not config.question_forcing_enabled:
            return False
            
        # Never ask consecutive questions
        if history and history[-1].get('role') == 'assistant' and '?' in history[-1].get('content', ''):
            return False
            
        # Probability based on emotion type (from manifesto)
        probs = {
            "anticipation": 0.85,
            "joy": 0.60,
            "sadness": 0.70,
            "anger": 0.30,
            "trust": 0.65,
            "fear": 0.45
        }
        
        base_prob = probs.get(vector_c.plutchik_primary, 0.50)
        return random.random() < base_prob

    def select_type(self, vector_c: Any, history: List[Dict]) -> str:
        # Simplified logic
        if vector_c.intensity > 0.8: return "HIGH_LEVEL"
        if vector_c.plutchik_primary == "trust": return "DUMBISH"
        return "LOW_LEVEL"

    async def generate_question(self, q_type: str, vector_c: Any, adapter: Any) -> str:
        # In a real implementation, this would use templates from YAML
        templates = {
            "HIGH_LEVEL": "What does this actually mean for you, in the long run?",
            "LOW_LEVEL": "How did that make you feel when it happened?",
            "DUMBISH": "Is that... is that always how it works?",
            "TRICKY": "But if that's true, then wouldn't everything else have to change?"
        }
        return templates.get(q_type, "What do you think?")
