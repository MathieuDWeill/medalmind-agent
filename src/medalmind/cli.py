from __future__ import annotations
from pathlib import Path
import json
import typer
from rich.console import Console
from rich.table import Table
from medalmind.pipeline import run_pipeline
from medalmind.tools.repo_writer import write_repo_scaffold, zip_directory

app = typer.Typer(help="MedalMind: turn Kaggle competition context into an iteration-ready repo.")
console = Console()

@app.command()
def analyze(brief: Path):
    result = run_pipeline(brief.read_text(encoding="utf-8"))
    console.print(f"[bold]Competition:[/bold] {result.brief.title}")
    console.print(f"[bold]Objective:[/bold] {result.brief.objective}")
    table = Table("Risk", "Title", "Detail")
    for level, items in [("HIGH", result.risk_report.high), ("MED", result.risk_report.medium), ("LOW", result.risk_report.low)]:
        for item in items:
            table.add_row(level, item.title, item.detail)
    console.print(table)

@app.command()
def build(brief: Path, out: Path = Path("generated_repo"), project_slug: str = "generated-kaggle-project"):
    result = run_pipeline(brief.read_text(encoding="utf-8"))
    write_repo_scaffold(result, out, project_slug=project_slug)
    console.print(f"Generated repo scaffold at [bold]{out}[/bold]")

@app.command("zip")
def zip_cmd(brief: Path, zip_out: Path = Path("generated-kaggle-project.zip"), project_slug: str = "generated-kaggle-project"):
    result = run_pipeline(brief.read_text(encoding="utf-8"))
    work = zip_out.with_suffix("")
    write_repo_scaffold(result, work, project_slug=project_slug)
    archive = zip_directory(work, zip_out)
    console.print(f"Generated zip at [bold]{archive}[/bold]")

@app.command()
def audit(brief: Path, out: Path = Path("medalmind-audit.json")):
    result = run_pipeline(brief.read_text(encoding="utf-8"))
    out.write_text(json.dumps(result.model_dump(), indent=2), encoding="utf-8")
    console.print(f"Saved audit to [bold]{out}[/bold]")
