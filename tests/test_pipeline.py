from pathlib import Path
from medalmind.pipeline import run_pipeline
from medalmind.security import scan_for_secret_patterns
from medalmind.tools.repo_writer import write_repo_scaffold

def test_pipeline_extracts_capstone_requirements():
    text = Path("examples/capstone_brief.md").read_text(encoding="utf-8")
    result = run_pipeline(text)
    assert "Writeup" in " ".join(result.brief.deliverables)
    assert result.repo_plan.files
    assert result.trace.events

def test_secret_scanner_flags_token():
    findings = scan_for_secret_patterns("api_key='sk-abc123456789ZZZZZZZZ'")
    assert findings

def test_repo_writer_creates_smoke_test(tmp_path):
    text = Path("examples/capstone_brief.md").read_text(encoding="utf-8")
    result = run_pipeline(text)
    out = tmp_path / "generated"
    write_repo_scaffold(result, out, project_slug="demo-project")
    assert (out / "README.md").exists()
    assert (out / "tests" / "test_smoke.py").exists()
