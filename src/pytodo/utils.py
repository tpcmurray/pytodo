from rich.console import Console
from rich.table import Table
from datetime import datetime

console = Console()

def print_tasks(tasks, show_done=False):
    if not tasks:
        console.print("[dim]No tasks.[/dim]")
        return

    table = Table(show_header=True, header_style="bold cyan")
    table.add_column("ID", style="dim", width=10)
    table.add_column("Prio", justify="center", width=5)
    table.add_column("Done", justify="center")
    table.add_column("Text")
    table.add_column("Due", style="magenta")
    table.add_column("Project", style="blue")

    for task in tasks:
        if not show_done and task.done:
            continue

        prio = "!" * task.priority if task.priority else " "
        done = "[green]✓[/green]" if task.done else " "
        due = task.due or "-"
        project = f"[{task.project}]" if task.project else ""

        style = "strike grey" if task.done else None

        table.add_row(
            task.id,
            prio,
            done,
            task.text,
            due,
            project,
            style=style
        )

    console.print(table)

def error(msg):
    console.print(f"[red]Error:[/red] {msg}")

def success(msg):
    console.print(f"[green]{msg}[/green]")