"""lumen-workbench-147 main entry point - FastAPI + CLI."""

import sys
import click
from fastapi import FastAPI

app = FastAPI(title="lumen-workbench-147", description="Agentic skills framework")

@app.get("/")
async def root():
    return {"message": "lumen-workbench-147 API", "version": "0.1.0"}


# --- CLI commands ---

@click.group()
def cli():
    """lumen CLI - Agentic skills framework."""
    pass


@cli.group()
def plan():
    """Plan management commands."""
    pass


@plan.command()
@click.argument("plan_file", type=click.Path(exists=True))
@click.option("--dry-run/--execute", default=False, help="Preview plan without executing")
def execute(plan_file, dry_run):
    """Execute a plan file or dry-run it."""
    import yaml
    
    with open(plan_file) as f:
        plan = yaml.safe_load(f)
    
    tasks = plan.get("tasks", [])
    
    if dry_run:
        click.echo(f"Plan: {plan.get('title', 'Unnamed')}")
        click.echo(f"Tasks: {len(tasks)}")
        for t in tasks:
            click.echo(f"  Task {t['id']}: {t['description']}")
        return
    
    click.echo(f"Executing plan: {plan.get('title', 'Unnamed')}")
    click.echo("=" * 60)
    
    for task in tasks:
        task_id = task["id"]
        description = task["description"]
        command = task["command"]
        
        click.echo(f"\nTask {task_id}: {description}")
        click.echo(f"Command: {command}")
        click.echo("-" * 40)
        
        import subprocess
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
        )
        
        # Use fixed task-done logic to record result
        _record_task_result(task_id, description, command, result)
    
    click.echo("\n" + "=" * 60)
    click.echo("Plan execution complete.")


def _record_task_result(task_id, description, command, result):
    """Record task result in ledger format (fixes #2342 issue)."""
    # Determine pass/fail from exit code
    if result.returncode == 0:
        result_str = "pass"
    else:
        result_str = "fail"
    
    # Get last non-blank line of stdout (but prefer exit status info)
    lines = [l for l in result.stdout.strip().split("\n") if l.strip()]
    last_line = lines[-1] if lines else ""
    
    # Build ledger line - include exit status and result, not just duration
    ledger_line = f"ledger: Task {task_id}: complete (tests: {command} -> {result_str})"
    
    click.echo(ledger_line)
    
    if result.stdout.strip():
        click.echo(f"  stdout: {result.stdout.strip()[-100:]}")
    if result.stderr.strip():
        click.echo(f"  stderr: {result.stderr.strip()[-100:]}")


if __name__ == "__main__":
    cli()
