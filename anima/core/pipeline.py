# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

import asyncio
import uuid
import structlog
from typing import List, Dict, Optional, Tuple, Any
from anima.config import settings
from anima.core.preprocessor import AnimaPreprocessor
from anima.core.emotion_state import EmotionalStateManager
from anima.core.pass_a import PassAEngine
from anima.core.pass_b import PassBEngine
from anima.core.blender import ECHOBlender
from anima.core.mode_selector import ModeSelector, QuestionParameters
from anima.core.generator import AnimaGenerator
from anima.core.output import AnimaOutputProcessor, FinalOutput
from anima.questions.forcing import QuestionForcingModule
from anima.registry.aer import AnimaEmotionRegistry
from anima.modes.mistake_engine import MistakeEngine
from anima.modes.mistake_catalog import AliveModeCatalog
from anima.modes.safety_boundary import SafetyBoundaryLayer

logger = structlog.get_logger(__name__)

class AnimaPipeline:
    """
    Main orchestration entry point for ANIMA-OS.
    Implements the Dual-Pass Emotional Infusion Engine.
    """
    def __init__(self, adapter: Any, registry: Any = None, est_manager: Any = None, mistake_catalog: Any = None, safety_boundary: Any = None):
        self.adapter = adapter
        self.preprocessor = AnimaPreprocessor()
        
        # Dependency Injection defaults to standard setup if not provided
        self.aer = registry or AnimaEmotionRegistry()
        self.est_manager = est_manager or EmotionalStateManager()
        
        self.mistake_catalog = mistake_catalog or AliveModeCatalog(Path(settings.registry_path) / "alive_mode")
        self.mistake_engine = MistakeEngine(self.mistake_catalog)
        
        if safety_boundary:
            self.safety_boundary = safety_boundary
        else:
            import yaml
            safety_path = Path(settings.registry_path) / "alive_mode" / "safety_rules.yaml"
            safety_rules = {}
            if safety_path.exists():
                with open(safety_path, 'r', encoding='utf-8') as f:
                    safety_rules = yaml.safe_load(f)
            self.safety_boundary = SafetyBoundaryLayer(safety_rules)
            
        self.pass_a = PassAEngine(adapter)
        self.pass_b = PassBEngine(adapter)
        self.blender = ECHOBlender()
        self.mode_selector = ModeSelector()
        self.generator = AnimaGenerator(adapter)
        self.output_processor = AnimaOutputProcessor()
        self.question_forcing = QuestionForcingModule()

    async def async_infuse(self, text: str, history: List[Dict] = None, 
                           session_id: str = None) -> FinalOutput:
        session_id = session_id or str(uuid.uuid4())
        history = history or []
        
        logger.info("Infusion process started", session_id=session_id, mode=settings.mode)
        
        # 1. Preprocess
        est = self.est_manager.get(session_id)
        preprocessed = self.preprocessor.preprocess(text, history, est)
        
        # 2. Parallel Passes (Pass-A and Pass-B)
        # Using asyncio.gather for simultaneous execution if enabled
        if settings.parallel_passes:
            vector_a, vector_b = await asyncio.gather(
                self.pass_a.analyze(text, self.aer),
                self.pass_b.analyze(preprocessed, self.aer, est)
            )
        else:
            vector_a = await self.pass_a.analyze(text, self.aer)
            vector_b = await self.pass_b.analyze(preprocessed, self.aer, est)
        
        # 3. ECHO Blending (1:4 Ratio)
        vector_c = self.blender.blend(vector_a, vector_b, settings)
        
        # 4. Mode Selection & Mistake Injection
        mode_params = self.mode_selector.select(vector_c, settings)
        
        if settings.mode == "alive":
            mistake = self.mistake_engine.select_mistake(vector_c, self.safety_boundary, history)
            if mistake:
                # Last check through safety boundary
                if self.safety_boundary.check(mistake, text, history):
                    mode_params.mistake_params = mistake
                else:
                    mode_params.mistake_params = self.safety_boundary.get_fallback()
        
        # 5. Question Forcing
        if settings.question_forcing_enabled:
            if self.question_forcing.should_ask(vector_c, history, settings):
                q_type = self.question_forcing.select_type(vector_c, history)
                mode_params.question_params = QuestionParameters(
                    type=q_type,
                    probability=1.0,
                    trigger_forced=True
                )
        
        # 6. Output-C Generation
        anima_output = await self.generator.generate(text, mode_params, vector_c, settings, session_id)
        
        # 7. Final Output Processing & EST Update
        final = self.output_processor.process(anima_output, self.est_manager, session_id, settings)
        
        logger.info("Infusion process complete", session_id=session_id)
        return final

    def infuse(self, text: str, history: List[Dict] = None, session_id: str = None) -> FinalOutput:
        """Synchronous wrapper for async_infuse."""
        return asyncio.run(self.async_infuse(text, history, session_id))

from pathlib import Path
