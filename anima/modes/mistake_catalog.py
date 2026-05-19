# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

import yaml
from pathlib import Path
from typing import List, Dict, Any, Optional
from pydantic import BaseModel
from anima.config import settings

class AliveModeCatalog:
    """
    Loads and indexes all mistake YAML files for the Mistake Engine.
    """
    def __init__(self, catalog_path: str):
        self.path = Path(catalog_path)
        self.type1: List[Dict] = []
        self.type2: List[Dict] = []
        self.type3: List[Dict] = []
        self.type4: List[Dict] = []
        self.load_catalogs()

    def load_catalogs(self):
        # Load from the specific YAML files generated earlier
        mistake_dir = self.path / "mistakes"
        
        t1_file = mistake_dir / "type1_microslips.yaml"
        if t1_file.exists():
            with open(t1_file, 'r', encoding='utf-8') as f:
                self.type1 = yaml.safe_load(f).get('mistakes', [])

        t2_file = mistake_dir / "type2_biases.yaml"
        if t2_file.exists():
            with open(t2_file, 'r', encoding='utf-8') as f:
                self.type2 = yaml.safe_load(f).get('mistakes', [])

        t3_file = mistake_dir / "type3_surges.yaml"
        if t3_file.exists():
            with open(t3_file, 'r', encoding='utf-8') as f:
                self.type3 = yaml.safe_load(f).get('mistakes', [])

        t4_file = mistake_dir / "type4_charming.yaml"
        if t4_file.exists():
            with open(t4_file, 'r', encoding='utf-8') as f:
                self.type4 = yaml.safe_load(f).get('mistakes', [])

    def get_for_emotion(self, emotion_id: str, mistake_type: int) -> List[Dict]:
        source = {1: self.type1, 2: self.type2, 3: self.type3, 4: self.type4}.get(mistake_type, [])
        # Filter by emotion_contexts if specified in the YAML
        return [m for m in source if not m.get('emotion_contexts') or emotion_id in m.get('emotion_contexts')]
