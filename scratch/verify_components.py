# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS Component Verification Script
# Constructed and Owned by Vecêstá.co
# ═══════════════════════════════════════════════════════════════════════

import sys
import os
from pathlib import Path

# Add project root to sys.path
sys.path.append(str(Path(__file__).parent.parent))

def verify():
    print("--- ANIMA-OS Component Verification ---")
    
    try:
        from anima.config import settings
        print("[OK] Config loaded")
        
        from anima.core.pipeline import AnimaPipeline
        
        # Mock adapter to avoid API calls
        class MockAdapter:
            async def chat(self, s, u): return "Mock Response"
            async def chat_json(self, s, u): return {"p": 0.1, "a": 0.2, "d": 0.3, "primary": "joy", "ids": ["joy"], "intensity": 0.5, "confidence": 0.9, "reasoning": "test"}
            async def embed(self, t): return [0.1] * 1536
            
        adapter = MockAdapter()
        pipeline = AnimaPipeline(adapter)
        print("[OK] Pipeline and components initialized")
        
        from anima.registry.loader import RegistryLoader
        loader = RegistryLoader(settings.registry_path)
        emotions = loader.load_emotions()
        situations = loader.load_situations()
        print(f"[OK] Registry Loader: Found {len(emotions)} emotions and {len(situations)} situations")
        
        from anima.modes.mistake_catalog import AliveModeCatalog
        catalog = AliveModeCatalog(Path(settings.registry_path) / "alive_mode")
        print(f"[OK] Alive Mode Catalog: Loaded {len(catalog.type1)} microslips, {len(catalog.type2)} biases, {len(catalog.type3)} surges, {len(catalog.type4)} charming errors")
        
        print("\n[SUCCESS] All core components are correctly structured and importable.")
        
    except Exception as e:
        print(f"\n[FAILURE] Component verification failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    verify()
