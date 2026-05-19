# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

from typing import List, Dict, Optional
from pydantic import BaseModel
from anima.core.emotion_state import EmotionalState

class PreprocessorOutput(BaseModel):
    text: str
    conversation_context: List[Dict]
    language_code: str
    cultural_profile: str
    depth_score: float
    topic_shift_score: float

class AnimaPreprocessor:
    """
    Parses conversation history into structured Context.
    """
    def __init__(self, default_culture: str = "en_western"):
        self.default_culture = default_culture

    def preprocess(self, text: str, history: List[Dict], est: EmotionalState) -> PreprocessorOutput:
        from anima.config import settings
        
        lang = self.detect_language(text)
        culture = self.resolve_cultural_profile(lang)
        depth = self.compute_depth_score(history)
        shift = self.compute_topic_shift(history)
        
        # Sanitize history to ensure role and content exist
        sanitized = [t for t in history if isinstance(t, dict) and 'role' in t and 'content' in t]
        
        # Truncate history here instead of down the pipeline
        truncated_history = sanitized[-settings.max_context_turns:] if sanitized else []
        
        return PreprocessorOutput(
            text=text,
            conversation_context=truncated_history,
            language_code=lang,
            cultural_profile=culture,
            depth_score=depth,
            topic_shift_score=shift
        )

    def detect_language(self, text: str) -> str:
        # Simplified for now. Production would use langdetect.
        return "en"

    def resolve_cultural_profile(self, lang_code: str, override: str = None) -> str:
        if override: return override
        mapping = {
            "en": "en_western",
            "pt": "pt_brazilian",
            "ja": "ja_japanese",
            "ko": "ko_korean"
        }
        return mapping.get(lang_code, self.default_culture)

    def compute_depth_score(self, history: List[Dict]) -> float:
        """Score based on turn count and message length."""
        if not history: return 0.0
        return min(1.0, len(history) / 20.0)

    def compute_topic_shift(self, history: List[Dict]) -> float:
        """Simplified metric for topic changes."""
        return 0.1 # Placeholder
