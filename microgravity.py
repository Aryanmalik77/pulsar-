import typer
import asyncio
import os
import sys

# Windows Unicode Handling
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        # Fallback for older python
        pass

import logging
from typing import Optional
from pathlib import Path

# Add current directory to path to ensure coding_agent is importable
sys.path.append(os.getcwd())

app = typer.Typer(name="microgravity", help="Microgravity - Advanced Swarm Operating System")

@app.command()
def onboard():
    """Configure Microgravity with API keys."""
    from coding_agent.utils import config
    
    typer.echo("--- Microgravity Onboarding ---")
    bot_token = typer.prompt("Enter your Telegram Bot Token")
    gemini_key = typer.prompt("Enter your Gemini API Key")
    
    config_file = Path("coding_agent/utils/config.py")
    content = f"""# Configuration for Telegram Bot and Gemini AI

TELEGRAM_BOT_TOKEN = "{bot_token}"
GEMINI_API_KEY = "{gemini_key}"
"""
    config_file.write_text(content)
    typer.echo(f"Configuration saved to {config_file}")

@app.command()
def gateway(
    verbose: bool = typer.Option(False, "--verbose", "-v", help="Show detailed logs"),
    workspace: Optional[str] = typer.Option(None, "--workspace", "-w", help="Workspace path")
):
    """Start the Microgravity Gateway."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(level=level, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    
    workspace_path = Path(workspace or os.getcwd()).resolve()
    pid_file = workspace_path / "gateway.pid"
    if pid_file.exists():
        try:
            old_pid = int(pid_file.read_text())
            os.kill(old_pid, 0)
            typer.secho(f"ERROR: Gateway already running with PID {old_pid}", fg=typer.colors.RED)
            raise typer.Exit(1)
        except (OSError, ValueError):
            pid_file.unlink(missing_ok=True)

    pid_file.write_text(str(os.getpid()))
    typer.echo(f"Starting Microgravity Gateway in {workspace_path} (PID: {os.getpid()})...")
    
    from coding_agent.core.agent import IntrospectionAgent
    
    async def run_services():
        typer.echo("Initializing Microgravity Swarm (Introspection + Swarm + Gateway)...")
        # IntrospectionAgent handles its own Bus, Gateway, and Channel initialization
        agent = IntrospectionAgent()
        
        typer.echo("Gateway Online. Listening for Telegram messages...")
        
        try:
            # We keep the main thread alive while the agent's background tasks handle the work
            while True:
                await asyncio.sleep(3600)
        except asyncio.CancelledError:
            typer.echo("Shutdown initiated...")
            
    try:
        asyncio.run(run_services())
    except KeyboardInterrupt:
        typer.echo("\nGateway stopped by user.")

@app.command()
def agent(
    message: Optional[str] = typer.Option(None, "--message", "-m", help="Message to send to the agent"),
    interactive: bool = typer.Option(True, "--interactive/--no-interactive", help="Start interactive mode")
):
    """Run the agent directly from CLI."""
    from coding_agent.core.agent import IntrospectionAgent
    typer.echo("Initializing Microgravity Agent...")
    agent = IntrospectionAgent()
    
    if message:
        # Run the agent's run method
        result = agent.run(message)
        # Handle Windows terminal encoding
        try:
            print(f"\n[MICROGRAVITY RESPONSE]\n{result}")
        except UnicodeEncodeError:
            print(f"\n[MICROGRAVITY RESPONSE]\n{result.encode('ascii', 'ignore').decode('ascii')}")
            
        # Give background swarm tasks a moment to initialize before CLI exit
        if "[SWARM_DELEGATION_ACTIVE]" in result:
             import time
             print("[SYSTEM] Swarm background task active. Keeping gateway alive for 5s to stabilize...")
             time.sleep(5)
    elif interactive:
        typer.echo("Interactive mode starting... (type 'exit' to quit)")
        while True:
            user_input = typer.prompt("You")
            if user_input.lower() in ["exit", "quit"]:
                break
            result = agent.run("general", user_input)
            typer.echo(f"\n[MICROGRAVITY RESPONSE]\n{result}")

if __name__ == "__main__":
    app()
