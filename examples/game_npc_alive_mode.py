# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

import asyncio
from rich.console import Console
from anima.core.pipeline import AnimaPipeline
from anima.adapters.openai import OpenAIAdapter
from anima.config import settings

console = Console()

async def npc_demo():
    adapter = OpenAIAdapter()
    pipeline = AnimaPipeline(adapter)
    
    # NPC: Elara, a weary archivist in a crumbling library
    history = [
        {"role": "user", "content": "The soldiers are coming for the books. We have to leave."},
        {"role": "assistant", "content": "I've spent forty years here. I won't let them burn the record of who we were."}
    ]
    
    settings.mode = "alive"
    
    print("--- ANIMA-OS: Game NPC 'Alive Mode' Demo ---")
    print("Scenario: A tense moment in a library under siege.\n")
    
    user_input = "Elara, please. They're at the gate. If we don't go now, we'll die with the books."
    
    with console.status("[teal]Simulating NPC internal emotional surge...[/teal]"):
        result = await pipeline.async_infuse(user_input, history=history, session_id="npc-demo")
        
    print(f"User: {user_input}")
    print(f"\nNPC (Elara): {result.text}")
    
    if result.metadata:
        print(f"\n[Metadata]")
        print(f"Emotion: {result.metadata['plutchik_primary']} (Intensity: {result.metadata['intensity']:.2f})")
        if result.metadata.get('mistake_applied'):
            print(f"Mistake Engine: {result.metadata['mistake_applied']}")

if __name__ == "__main__":
    asyncio.run(npc_demo())
