# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

import yaml
from pathlib import Path
from typing import List, Any
from anima.models.emotion import Emotion
from anima.models.situation import Situation

class RegistryLoader:
    """
    Loads and validates all YAML files in emotion_registry/.
    """
    def __init__(self, registry_path: str):
        self.path = Path(registry_path)

    def load_emotions(self) -> List[Emotion]:
        emotions = []
        emotion_dir = self.path / "emotions"
        for p in emotion_dir.rglob("*.yaml"):
            with open(p, 'r', encoding='utf-8') as f:
                data = yaml.safe_load(f)
                emotions.append(Emotion(**data))
        return emotions

    def load_situations(self) -> List[Situation]:
        situations = []
        situation_dir = self.path / "situations"
        for p in situation_dir.rglob("*.yaml"):
            with open(p, 'r', encoding='utf-8') as f:
                data = yaml.safe_load(f)
                situations.append(Situation(**data))
        return situations

    def validate_registry(self) -> Dict[str, Any]:
        """Checks all YAML files for schema compliance."""
        # Simple implementation
        try:
            self.load_emotions()
            self.load_situations()
            return {"status": "valid", "errors": []}
        except Exception as e:
            return {"status": "invalid", "errors": [str(e)]}
