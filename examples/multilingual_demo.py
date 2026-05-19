# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

import asyncio
from anima.core.pipeline import AnimaPipeline
from anima.adapters.openai import OpenAIAdapter
from anima.config import settings

async def demo():
    adapter = OpenAIAdapter()
    pipeline = AnimaPipeline(adapter)
    
    text = "It is quiet now, and everything feels still."
    
    profiles = ["en_western", "ja_japanese", "pt_brazilian", "ko_korean"]
    
    print(f"Original Text: '{text}'\n")
    print("--- Cultural Calibration Demo ---")
    
    for profile in profiles:
        settings.cultural_profile = profile
        result = await pipeline.async_infuse(text)
        
        print(f"\n[{profile.upper()}]")
        print(f"Output: {result.text}")
        if result.metadata:
            print(f"PAD: {result.metadata['pad_coords']}")

if __name__ == "__main__":
    asyncio.run(demo())
