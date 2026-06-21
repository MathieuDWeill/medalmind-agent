from __future__ import annotations
from pathlib import Path
import shutil
from medalmind.models import PipelineResult

def write_repo_scaffold(result: PipelineResult, out_dir: Path, project_slug: str = "generated-kaggle-project") -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    pkg_name = project_slug.replace("-", "_")
    for folder in ["tests", "docs", "notebooks", "configs", "experiments", "submission", f"src/{pkg_name}"]:
        (out_dir / folder).mkdir(parents=True, exist_ok=True)
    (out_dir / "README.md").write_text(result.generated_readme + "\n", encoding="utf-8")
    (out_dir / ".env.example").write_text("# Add local-only environment variables here. Do not commit secrets.\n", encoding="utf-8")
    (out_dir / "pyproject.toml").write_text(_pyproject(project_slug), encoding="utf-8")
    pkg = out_dir / "src" / pkg_name
    (pkg / "__init__.py").write_text("", encoding="utf-8")
    (pkg / "pipeline.py").write_text('def run_baseline():\n    """Replace this with the competition baseline pipeline."""\n    return {"status": "ok", "message": "baseline placeholder"}\n', encoding="utf-8")
    (pkg / "evaluation.py").write_text('def evaluate(predictions, targets=None):\n    """Replace with local validation metric or judging rubric proxy."""\n    return {"score": None, "notes": "metric not implemented yet"}\n', encoding="utf-8")
    (out_dir / "tests" / "test_smoke.py").write_text(f'from {pkg_name}.pipeline import run_baseline\n\ndef test_baseline_runs():\n    assert run_baseline()["status"] == "ok"\n', encoding="utf-8")
    (out_dir / "docs" / "compliance.md").write_text(_compliance(result), encoding="utf-8")
    (out_dir / "docs" / "submission_checklist.md").write_text(_checklist(result), encoding="utf-8")
    (out_dir / "docs" / "architecture.md").write_text("# Architecture\n\n```text\nCompetition context → Parser → Compliance → Strategy → Repo scaffold → Submission assets\n```\n", encoding="utf-8")
    (out_dir / "experiments" / "experiment_log.md").write_text("# Experiment log\n\n| ID | Hypothesis | Change | Result | Decision |\n|---|---|---|---|---|\n| 001 | Baseline runs | Initial scaffold | Pending | Run first |\n", encoding="utf-8")
    (out_dir / "submission" / "writeup_draft.md").write_text(f"# Writeup draft\n\n## Problem\n\n{result.brief.objective}\n\n## Solution\n\nDescribe the project, architecture, tools, and user value.\n", encoding="utf-8")
    (out_dir / "submission" / "video_script.md").write_text("# Demo video script\n\n0:00 Problem\n0:30 Solution\n1:00 Architecture\n1:30 Demo\n3:00 Technical implementation\n4:00 Safety and next steps\n", encoding="utf-8")

def zip_directory(source_dir: Path, zip_path: Path) -> Path:
    base = zip_path.with_suffix("")
    archive = shutil.make_archive(str(base), "zip", root_dir=source_dir.parent, base_dir=source_dir.name)
    return Path(archive)

def _pyproject(name: str) -> str:
    return f'''[build-system]\nrequires = ["setuptools>=68", "wheel"]\nbuild-backend = "setuptools.build_meta"\n\n[project]\nname = "{name}"\nversion = "0.1.0"\ndescription = "Generated Kaggle competition project"\nrequires-python = ">=3.10"\ndependencies = []\n\n[project.optional-dependencies]\ndev = ["pytest>=8"]\n\n[tool.setuptools]\npackage-dir = {{"" = "src"}}\n\n[tool.setuptools.packages.find]\nwhere = ["src"]\n'''

def _compliance(result: PipelineResult) -> str:
    lines = ["# Compliance checklist", ""]
    for level, items in [("High", result.risk_report.high), ("Medium", result.risk_report.medium), ("Low", result.risk_report.low)]:
        lines.append(f"## {level}")
        lines.extend(["- No items detected."] if not items else [f"- [ ] **{i.title}** — {i.detail}" for i in items])
        lines.append("")
    return "\n".join(lines)

def _checklist(result: PipelineResult) -> str:
    lines = ["# Submission checklist", ""]
    lines.extend(f"- [ ] {d}" for d in result.brief.deliverables)
    lines.extend(["- [ ] README has setup and reproduction instructions", "- [ ] Tests pass from a clean environment", "- [ ] No secrets or API keys committed", "- [ ] External data/tools documented", "- [ ] Final deadline confirmed in local timezone"])
    return "\n".join(lines) + "\n"
