# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

import os
from pathlib import Path
from typing import Optional, Literal, Tuple
from pydantic_settings import BaseSettings, SettingsConfigDict

class AnimaConfig(BaseSettings):
    """
    ANIMA-OS Configuration Engine.
    Constructed and Owned by Vecêstá.co.
    """
    mode: Literal["immortal", "alive"] = "immortal"
    echo_ratio_alpha: float = 0.25
    echo_ratio_beta: float = 0.75
    echo_preset: Optional[str] = None  # chat/narrative/therapeutic/academic
    
    model_provider: str = "openai"
    analysis_model: str = "gpt-4o-mini"
    generation_model: str = "gpt-4o"
    
    ollama_url: str = "http://localhost:11434"
    openai_api_key: Optional[str] = None
    anthropic_api_key: Optional[str] = None
    google_api_key: Optional[str] = None
    groq_api_key: Optional[str] = None
    deepseek_api_key: Optional[str] = None
    grok_api_key: Optional[str] = None
    
    redis_url: str = "redis://localhost:6379"
    chroma_path: str = str(Path.home() / ".anima" / "chromadb")
    registry_path: str = "./emotion_registry"
    
    cultural_profile: str = "en_western"
    est_decay_rate: float = 0.15
    question_forcing_enabled: bool = True
    alive_max_intensity: float = 0.7
    log_level: str = "INFO"
    emit_emotion_metadata: bool = False
    parallel_passes: bool = True
    max_context_turns: int = 10

    model_config = SettingsConfigDict(
        env_prefix="ANIMA_",
        case_sensitive=False,
        env_file=".env",
        env_file_encoding="utf-8"
    )

    def get_echo_weights(self) -> Tuple[float, float]:
        """
        Calculates the α and β weights based on presets.
        ECHO Ratio™: α (Logic) vs β (Emotion).
        """
        presets = {
            "chat": (0.30, 0.70),
            "narrative": (0.15, 0.85),
            "therapeutic": (0.20, 0.80),
            "academic": (0.40, 0.60)
        }
        if self.echo_preset and self.echo_preset in presets:
            return presets[self.echo_preset]
        return (self.echo_ratio_alpha, self.echo_ratio_beta)

    def validate_api_keys(self) -> list[str]:
        """Returns a list of missing API keys for the configured provider."""
        missing = []
        if self.model_provider == "openai" and not self.openai_api_key:
            missing.append("OPENAI_API_KEY")
        elif self.model_provider == "anthropic" and not self.anthropic_api_key:
            missing.append("ANTHROPIC_API_KEY")
        # Add more validations as needed
        return missing

# Global settings instance
settings = AnimaConfig()
