# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

import json
from typing import Dict, Any, List
from anima.config import settings

class EmotionalStateTracker:
    """
    EST (Emotional State Tracking): Persistently tracks the PAD state 
    and recent history of a user session.
    """
    def __init__(self, session_id: str):
        self.session_id = session_id
        # In a production environment, this would use Redis.
        # Fallback to in-memory for basic functionality.
        self._state = {
            "p": 0.0,
            "a": 0.0,
            "d": 0.0,
            "current_emotions": [],
            "context_stack": [],
            "turn_count": 0
        }

    def update_pad(self, delta_p: float, delta_a: float, delta_d: float):
        self._state["p"] = max(-1.0, min(1.0, self._state["p"] + delta_p))
        self._state["a"] = max(-1.0, min(1.0, self._state["a"] + delta_a))
        self._state["d"] = max(-1.0, min(1.0, self._state["d"] + delta_d))

    def set_emotions(self, emotions: List[str]):
        self._state["current_emotions"] = emotions

    def push_context(self, situation_id: str, turns: int):
        self._state["context_stack"].append({"id": situation_id, "remaining": turns})

    def tick(self):
        """Called at the end of every turn to decay states and context."""
        self._state["turn_count"] += 1
        # Decay PAD toward 0 (baseline)
        self._state["p"] *= 0.9
        self._state["a"] *= 0.9
        self._state["d"] *= 0.9
        
        # Age context stack
        for ctx in self._state["context_stack"]:
            ctx["remaining"] -= 1
        self._state["context_stack"] = [c for c in self._state["context_stack"] if c["remaining"] > 0]

    def get_state(self) -> Dict[str, Any]:
        return self._state
