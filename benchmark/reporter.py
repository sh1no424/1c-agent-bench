from rich.console import Console
from rich.panel import Panel
from rich.align import Align
from rich.table import Table
from benchmark.schemas import TaskResult
console = Console()
def show_banner():
    console.print(
    Panel(
        "ai agent evaluation framework",
        title = "1c agent benchmark",
        border_style="cyan"
    ),
)
    
def show_results(runs: list) -> TaskResult:
    table = Table(title="experiment history")
    table.add_column("task_id", style="cyan")
    table.add_column("model", justify="right")
    table.add_column("duration", justify="right")
    table.add_column("status", justify="right")
    table.add_column("score", justify="right")
    for run in runs:
        if run["evaluation"] == None:
            table.add_row(run["task_id"], run['model'], str(run["duration"]), str(run["status"]), "---")
        else:
            table.add_row(run["task_id"], run['model'], str(run["duration"]), str(run["status"]), str(run["evaluation"]["score"]))
    console.print(table)
