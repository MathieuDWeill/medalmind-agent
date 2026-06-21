from __future__ import annotations
import json
from pathlib import Path
from medalmind.models import PipelineResult

def save_audit(result: PipelineResult, path: Path) -> None:
    path.write_text(json.dumps(result.model_dump(), indent=2), encoding="utf-8")
