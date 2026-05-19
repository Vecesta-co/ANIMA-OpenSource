# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

import math
from datetime import datetime
from typing import Dict, Any, Optional
from pydantic import BaseModel, Field

class PADVector(BaseModel):
    pleasure: float = 0.0
    arousal: float = 0.0
    dominance: float = 0.0

class EmotionalState(BaseModel):
    """
    A rolling PAD vector that persists across conversation turns.
    """
    pleasure: float = 0.0
    arousal: float = 0.0
    dominance: float = 0.0
    dominant_plutchik: str = "neutral"
    turn_count: int = 0
    last_updated: datetime = Field(default_factory=datetime.now)

    def update(self, new_p: float, new_a: float, new_d: float, decay_rate: float) -> "EmotionalState":
        """
        Updates the PAD state with decay.
        """
        # Apply decay to existing state
        self.pleasure *= (1.0 - decay_rate)
        self.arousal *= (1.0 - decay_rate)
        self.dominance *= (1.0 - decay_rate)
        
        # Add new influence
        self.pleasure = max(-1.0, min(1.0, self.pleasure + new_p))
        self.arousal = max(-1.0, min(1.0, self.arousal + new_a))
        self.dominance = max(-1.0, min(1.0, self.dominance + new_d))
        
        self.turn_count += 1
        self.last_updated = datetime.now()
        return self

    def get_intensity(self) -> float:
        """Euclidean distance from PAD origin."""
        return math.sqrt(self.pleasure**2 + self.arousal**2 + self.dominance**2)

    def get_emotional_summary(self) -> str:
        """Natural language description of the state."""
        # Simple mapping for now
        if self.get_intensity() < 0.2:
            return "neutral and centered"
        
        desc = []
        if self.pleasure > 0.3: desc.append("positive")
        elif self.pleasure < -0.3: desc.append("negative")
        
        if self.arousal > 0.3: desc.append("high-energy")
        elif self.arousal < -0.3: desc.append("low-energy")
        
        if self.dominance > 0.3: desc.append("dominant")
        elif self.dominance < -0.3: desc.append("vulnerable")
        
        return " and ".join(desc) if desc else "subtly expressive"

class EmotionalStateManager:
    """
    Manages session-scoped emotional states. 
    Production implementation uses Redis if configured, otherwise falls back to memory.
    """
    def __init__(self, redis_url: str = None):
        from anima.config import settings
        self.redis_url = redis_url or getattr(settings, 'redis_url', None)
        self.redis = None
        self._states: Dict[str, EmotionalState] = {}
        if self.redis_url:
            try:
                import redis
                client = redis.from_url(self.redis_url, decode_responses=True)
                client.ping()
                self.redis = client
            except (ImportError, Exception):
                self.redis = None

    def get(self, session_id: str) -> EmotionalState:
        if self.redis:
            import json
            data = self.redis.get(f"anima:est:{session_id}")
            if data:
                return EmotionalState(**json.loads(data))
            return self.initialize(session_id)
            
        if session_id not in self._states:
            return self.initialize(session_id)
        return self._states[session_id]

    def save(self, session_id: str, state: EmotionalState) -> None:
        if self.redis:
            self.redis.set(f"anima:est:{session_id}", state.model_dump_json(), ex=86400) # 24h expiry
        else:
            self._states[session_id] = state

    def clear(self, session_id: str) -> None:
        if self.redis:
            self.redis.delete(f"anima:est:{session_id}")
        elif session_id in self._states:
            del self._states[session_id]

    def initialize(self, session_id: str) -> EmotionalState:
        state = EmotionalState()
        self.save(session_id, state)
        return state
