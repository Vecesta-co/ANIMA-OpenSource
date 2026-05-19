# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

import typer
from rich.console import Console
from anima import __version__
from anima.cli.commands.infuse import infuse_cmd
from anima.cli.commands.demo import demo_cmd
from anima.cli.commands.registry import registry_stats, registry_search

app = typer.Typer(
    help="ANIMA-OS CLI: Give your AI a soul.",
    no_args_is_help=True
)

console = Console()

@app.command()
def version():
    """Show the version of ANIMA-OS."""
    console.print(f"[bold teal]ANIMA-OS[/bold teal] version [bold]{__version__}[/bold]")
    console.print("Constructed and Owned by [bold white]Vecêstá.co[/bold white]")

# Register subcommands
app.command(name="infuse")(infuse_cmd)
app.command(name="demo")(demo_cmd)
app.command(name="stats")(registry_stats)
app.command(name="search")(registry_search)

@app.command()
def chat(mode: str = "alive"):
    """Start an interactive session with ANIMA-OS."""
    console.print(f"Starting interactive session in [bold magenta]{mode}[/bold magenta] mode...")
    console.print("Type 'exit' to quit.")
    # In production, this would call interactive_companion logic
    pass

if __name__ == "__main__":
    app()
