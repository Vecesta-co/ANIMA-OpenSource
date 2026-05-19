# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

import typer
import asyncio
from rich.console import Console
from anima.core.pipeline import AnimaPipeline
from anima.adapters.openai import OpenAIAdapter

console = Console()

def demo_cmd():
    """Run a quick demo of the ANIMA-OS pipeline."""
    adapter = OpenAIAdapter()
    pipeline = AnimaPipeline(adapter)
    
    text = "It's a beautiful day."
    history = []
    
    async def run():
        console.print(f"Running demo infusion for: [italic]'{text}'[/italic]")
        result = await pipeline.async_infuse(text, history=history)
        console.print(f"\n[bold teal]ANIMA-OS:[/bold teal] {result.text}")

    asyncio.run(run())
