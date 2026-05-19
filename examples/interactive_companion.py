# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

import asyncio
import structlog
from rich.console import Console
from rich.live import Live
from rich.table import Table
from anima.core.pipeline import AnimaPipeline
from anima.adapters.openai import OpenAIAdapter
from anima.config import settings

console = Console()

async def interactive_loop():
    adapter = OpenAIAdapter()
    pipeline = AnimaPipeline(adapter)
    session_id = "companion-demo"
    history = []
    
    settings.mode = "alive"
    
    console.print(Panel("Welcome to the ANIMA-OS Interactive Companion.", title="Vecêstá.co", border_style="teal"))
    console.print("[dim]Mode: ALIVE | ECHO Ratio™: 0.25/0.75[/dim]\n")

    while True:
        user_input = console.input("[bold cyan]You:[/bold cyan] ")
        if user_input.lower() in ["exit", "quit"]:
            break
            
        with console.status("[teal]Thinking with soul...[/teal]"):
            result = await pipeline.async_infuse(user_input, history=history, session_id=session_id)
            
        console.print(f"\n[bold magenta]ANIMA:[/bold magenta] {result.text}\n")
        
        # Display state evolution
        if result.metadata:
            meta = result.metadata
            table = Table(title="Emotional State evolution", box=None)
            table.add_column("Primary", style="teal")
            table.add_column("Intensity", style="white")
            table.add_column("PAD (P,A,D)", style="dim")
            
            table.add_row(
                meta['plutchik_primary'], 
                f"{meta['intensity']:.2f}",
                f"({meta['pad_coords']['pleasure']:.2f}, {meta['pad_coords']['arousal']:.2f}, {meta['pad_coords']['dominance']:.2f})"
            )
            console.print(table)
            
        history.append({"role": "user", "content": user_input})
        history.append({"role": "assistant", "content": result.text})

from rich.panel import Panel

if __name__ == "__main__":
    asyncio.run(interactive_loop())
