# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

import pytest
import asyncio
from pathlib import Path

from anima.core.pipeline import AnimaPipeline
from anima.config import settings
from anima.registry.aer import AnimaEmotionRegistry
from anima.models.emotion import Emotion

class MockAdapter:
    """Mock adapter for consistent unit testing."""
    async def chat(self, system_prompt, user_input):
        return "This is a mocked response."

    async def chat_json(self, system_prompt, user_input):
        return {
            "p": 0.8, "a": 0.6, "d": 0.4,
            "primary": "joy",
            "secondary": "trust",
            "intensity": 0.7,
            "ids": ["joy", "euphoria"],
            "situation_ids": ["sensory_sudden_beauty"],
            "cultural_mods": {},
            "weight": 0.8,
            "carries_forward": 3,
            "confidence": 0.95,
            "reasoning": "Mocked context."
        }

    async def embed(self, text):
        return [0.1] * 1536

class MockVectorStore:
    def query_emotions(self, text, n_results): return {"ids": [["joy"]]}
    def query_situations(self, text, n_results): return {"ids": [["sensory_sudden_beauty"]]}
    def upsert_emotion(self, id, doc, meta): pass
    def upsert_situation(self, id, doc, meta): pass

@pytest.fixture
def test_pipeline():
    settings.mode = "immortal"
    settings.emit_emotion_metadata = True
    
    adapter = MockAdapter()
    
    # Setup mock registry
    aer = AnimaEmotionRegistry()
    aer.vector_store = MockVectorStore()
    
    # We bypass loader for pure unit test speed, using a mock emotion
    mock_emotion = Emotion(
        emotion_id="joy", display_name="Joy", plutchik_primary="joy", plutchik_intensity=0.8,
        russell_valence=0.8, russell_arousal=0.5, pad_pleasure=0.8, pad_arousal=0.5, pad_dominance=0.4,
        description="A feeling of great pleasure and happiness.",
        expression_markers={"longer_sentences": True, "shorter_sentences": False, "metaphor_density": "high", "question_frequency": "low", "past_tense_preference": False, "hedging_language": False, "directness": "high", "warmth": "high", "silence_signals": [], "energy_words": []},
        cultural_variants={}, alive_mode_compatible={"type1_probability": 0.1, "type2_biases": [], "type3_probability": 0.1, "type4_probability": 0.1},
        question_types={"high_level": [], "low_level": [], "dumbish": [], "tricky": []},
        generation_prompt_fragment="Feel joy."
    )
    aer._emotions_cache["joy"] = mock_emotion
    
    return AnimaPipeline(adapter=adapter, registry=aer)

@pytest.mark.asyncio
async def test_pipeline_async_infuse_immortal(test_pipeline):
    result = await test_pipeline.async_infuse("This is a beautiful day.", history=[])
    
    assert result.text == "This is a mocked response."
    assert result.metadata is not None
    assert result.metadata["plutchik_primary"] == "joy"
    assert "pad_coords" in result.metadata

@pytest.mark.asyncio
async def test_pipeline_async_infuse_alive(test_pipeline):
    settings.mode = "alive"
    result = await test_pipeline.async_infuse("I don't know...", history=[])
    
    assert result.text == "This is a mocked response."
    assert result.metadata is not None
    # Depending on probabilities, a mistake might be applied, but it won't crash
