from __future__ import annotations
from pathlib import Path
from medalmind.pipeline import run_pipeline
from medalmind.tools.repo_writer import write_repo_scaffold, zip_directory

class MedalMindMCPServer:
    """Small MCP-style tool surface used by the agents and demo."""
    def analyze_competition(self, context: str) -> dict:
        return run_pipeline(context).model_dump()
    def generate_repo(self, context: str, out_dir: str, project_slug: str) -> str:
        result = run_pipeline(context)
        path = Path(out_dir)
        write_repo_scaffold(result, path, project_slug=project_slug)
        return str(path)
    def generate_zip(self, context: str, out_zip: str, project_slug: str) -> str:
        result = run_pipeline(context)
        work = Path(out_zip).with_suffix("")
        write_repo_scaffold(result, work, project_slug=project_slug)
        return str(zip_directory(work, Path(out_zip)))
