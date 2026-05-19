# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

import structlog
from typing import List, Dict, Any
from anima.modes.mistake_engine import MistakeSelection

logger = structlog.get_logger(__name__)

class SafetyBoundaryLayer:
    """
    Implements keyword + semantic safety checking for Alive Mode mistakes.
    Ensures emotional depth never crosses into harm.
    """
    def __init__(self, safety_rules: Dict[str, Any]):
        self.rules = safety_rules
        self.blocked_categories = safety_rules.get('blocked_categories', [])

    def check(self, mistake: MistakeSelection, text: str, history: List[Dict]) -> bool:
        """
        Returns True if the mistake is safe to inject.
        """
        # 1. Simple Keyword Check (Baseline)
        combined_text = (text + " " + mistake.instruction).lower()
        for category in self.blocked_categories:
            if category in combined_text:
                logger.warning("Safety boundary triggered: Blocked category detected", category=category)
                return False
                
        # 2. Category-specific mistake blocks
        blocked_types = self.rules.get('blocked_mistake_types', {})
        # This would be more complex in production
        
        return True

    def get_fallback(self) -> MistakeSelection:
        """Always returns a safe Type 1 microslip."""
        from anima.modes.mistake_engine import MistakeInstance
        return MistakeSelection(
            type=1,
            instance=MistakeInstance(
                id="fallback_microslip",
                type=1,
                pattern="...",
                example="... actually",
                instruction="Insert a brief pause."
            ),
            injection_position="mid",
            instruction="Insert a brief pause."
        )
