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
    
    text = "It's fine. I'm used to it."
    history = [{"role": "user", "content": "I'm sorry, I have to cancel our dinner again."}]
    
    # Ratios to test: (Alpha/Logic, Beta/Emotion)
    ratios = [
        (0.25, 0.75), # Default: Deeply Contextual
        (0.50, 0.50), # Balanced
        (0.90, 0.10)  # Logic Dominant: Clinical/Literal
    ]
    
    print("--- ANIMA-OS: Custom ECHO Ratio™ Demo ---")
    print(f"Context: {history[0]['content']}")
    print(f"Input: '{text}'\n")
    
    for alpha, beta in ratios:
        settings.echo_ratio_alpha = alpha
        settings.echo_ratio_beta = beta
        
        result = await pipeline.async_infuse(text, history=history)
        
        print(f"\n[ECHO Ratio α={alpha:.2f} / β={beta:.2f}]")
        print(f"Output: {result.text}")

if __name__ == "__main__":
    asyncio.run(demo())
