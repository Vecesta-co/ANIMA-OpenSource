# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

import typer
import asyncio
from rich.console import Console
from rich.panel import Panel
from anima.core.pipeline import AnimaPipeline
from anima.adapters.openai import OpenAIAdapter

console = Console()

def infuse_cmd(text: str, mode: str = "immortal", session_id: str = "cli-session"):
    """Infuse text with emotional depth via the CLI."""
    adapter = OpenAIAdapter()
    pipeline = AnimaPipeline(adapter)
    
    async def run():
        result = await pipeline.async_infuse(text, session_id=session_id)
        
        console.print(Panel(result.text, title=f"ANIMA-OS Output [{mode.upper()}]", border_style="teal"))
        if result.metadata:
            console.print(f"[dim]Dominant Emotion: {result.metadata['plutchik_primary']} (Intensity: {result.metadata['intensity']:.2f})[/dim]")

    asyncio.run(run())
