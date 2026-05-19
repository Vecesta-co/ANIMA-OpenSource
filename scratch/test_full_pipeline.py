# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS Full Pipeline Test (Mocked Adapter & Vector Store)
# Constructed and Owned by Vecêstá.co
# ═══════════════════════════════════════════════════════════════════════

import asyncio
import sys
from pathlib import Path

# Add project root to sys.path
sys.path.append(str(Path(__file__).parent.parent))

from anima.core.pipeline import AnimaPipeline
from anima.config import settings

class MockAdapter:
    """Mock LLM adapter to avoid external API calls during testing."""
    async def chat(self, system_prompt, user_input):
        print(f"\n[MOCK ADAPTER] Chat called with system_prompt length: {len(system_prompt)}")
        return "This is a mock emotional response infused with the soul of ANIMA-OS."

    async def chat_json(self, system_prompt, user_input):
        print(f"[MOCK ADAPTER] Analysis called for: '{user_input[:20]}...'")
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
            "reasoning": "User mentioned something beautiful, triggering joy and wonder."
        }

    async def embed(self, text):
        return [0.1] * 1536

class MockVectorStore:
    """Mock Vector Store to bypass ChromaDB/ONNXRuntime dependencies."""
    def query_emotions(self, text, n_results): return {"ids": [["joy"]]}
    def query_situations(self, text, n_results): return {"ids": [["sensory_sudden_beauty"]]}
    def upsert_emotion(self, id, doc, meta): pass
    def upsert_situation(self, id, doc, meta): pass

async def test_infusion():
    print("--- ANIMA-OS: Full Pipeline Test (Mocked) ---")
    
    # 1. Initialize with Mock Adapter
    adapter = MockAdapter()
    pipeline = AnimaPipeline(adapter)
    
    # 2. Patch components to bypass local DB requirements
    pipeline.aer.vector_store = MockVectorStore()
    
    # 3. Manually populate the AER cache from the YAML registry
    from anima.registry.loader import RegistryLoader
    loader = RegistryLoader(settings.registry_path)
    emotions = loader.load_emotions()
    for e in emotions: 
        pipeline.aer._emotions_cache[e.emotion_id] = e
    
    situations = loader.load_situations()
    for s in situations: 
        pipeline.aer._situations_cache[s.situation_id] = s
    
    # 4. Enable metadata emission for observability
    settings.emit_emotion_metadata = True
    
    print("\n[STEP 1] Testing Immortal Mode")
    settings.mode = "immortal"
    result = await pipeline.async_infuse(
        text="I just saw the most amazing sunset.",
        history=[]
    )
    print(f"\nResult Text: {result.text}")
    print(f"Metadata: {result.metadata['plutchik_primary']} | PAD: {result.metadata['pad_coords']}")
    
    print("\n" + "="*50)
    
    print("\n[STEP 2] Testing Alive Mode")
    settings.mode = "alive"
    result = await pipeline.async_infuse(
        text="I... I don't know what to say.",
        history=[{"role": "user", "content": "I just saw the most amazing sunset."},
                 {"role": "assistant", "content": result.text}]
    )
    print(f"\nResult Text: {result.text}")
    if result.metadata.get('mistake_applied'):
        print(f"Mistake Applied: {result.metadata['mistake_applied']}")
    
    print("\n[SUCCESS] Pipeline completed both modes successfully.")

if __name__ == "__main__":
    asyncio.run(test_infusion())
