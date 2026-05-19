# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

import asyncio
from anima.core.pipeline import AnimaPipeline

async def main():
    # 1. Initialize the pipeline
    pipeline = AnimaPipeline()
    
    # 2. Infuse a simple response with emotional context
    print("--- ANIMA-OS: Basic Infusion Example ---")
    result = await pipeline.async_infuse(
        text="I understand your frustration.",
        history=[{"role": "user", "content": "I've been waiting for this for three hours and it's still not working."}]
    )
    
    print(f"\nInfused Text:\n{result.text}")
    print(f"\nEmotional State: {result.metadata['pad_coords'] if result.metadata else 'Hidden'}")

if __name__ == "__main__":
    asyncio.run(main())
