# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

import typer
from rich.console import Console
from rich.table import Table
from anima.registry.aer import AnimaEmotionRegistry

console = Console()

def registry_stats():
    """Show statistics about the Soul Files in the registry."""
    registry = AnimaEmotionRegistry()
    stats = registry.stats()
    
    table = Table(title="ANIMA-OS Registry Stats", border_style="teal")
    table.add_column("Category", style="cyan")
    table.add_column("Count", style="white")
    
    for k, v in stats.items():
        table.add_row(k.capitalize(), str(v))
        
    console.print(table)

def registry_search(query: str):
    """Search for emotions or situations in the registry."""
    registry = AnimaEmotionRegistry()
    results = registry.search_emotions_by_embedding(query)
    
    if not results:
        console.print(f"No results found for '{query}'.")
        return
        
    console.print(f"Search results for [italic]'{query}'[/italic]:")
    for r in results:
        console.print(f"- [bold teal]{r.display_name}[/bold teal]: {r.description[:100]}...")
