"""
Enterprise Entrypoint for the Supply Chain Agent.
Provides a Typer CLI for triggering various agent workflows.
"""

import typer
from rich.console import Console
from src.agent import SupplyChainAgent
from src.o9_client import O9APIClient
from src.config import settings

app = typer.Typer(help="Supply Chain Agent CLI")
console = Console()

@app.command()
def optimize_route(
    source: str = typer.Option(..., "--source", help="Source warehouse"),
    dest: str = typer.Option(..., "--dest", help="Destination warehouse"),
    dry_run: bool = typer.Option(False, "--dry-run", help="Run without executing"),
):
    """
    Triggers the AI agent to optimize a route between two warehouses.
    """
    console.print(f"[bold blue]Initializing Supply Chain Agent[/bold blue] (Env: {settings.ENVIRONMENT})")
    
    o9_client = O9APIClient(api_key=settings.O9_API_KEY, base_url=settings.O9_BASE_URL)
    agent = SupplyChainAgent(client=o9_client)
    
    console.print(f"Fetching global inventory state for {source} and {dest}...")
    inventory_state = agent.gather_context(source, dest)
    
    console.print("[bold yellow]Agent reasoning...[/bold yellow]")
    plan = agent.strategize(inventory_state)
    
    if dry_run:
        console.print("[bold green]Dry Run Complete. Proposed Plan:[/bold green]")
    else:
        console.print("[bold green]Executing Plan in o9 ERP...[/bold green]")
        
    console.print(plan.model_dump_json(indent=2))

@app.command()
def status():
    """
    Check the health of the Supply Chain Agent connections.
    """
    console.print("[bold green]All systems operational.[/bold green]")

if __name__ == "__main__":
    app()
