from __future__ import annotations
from medalmind.models import AgentTrace, CompetitionBrief, RepoFile, RepoPlan, RiskReport, RoadmapStep

class RepoArchitectAgent:
    def __init__(self, trace: AgentTrace): self.trace = trace
    def run(self, brief: CompetitionBrief, risks: RiskReport, roadmap: list[RoadmapStep]) -> RepoPlan:
        tree = '''project-name/
├── README.md
├── pyproject.toml
├── .env.example
├── src/project_name/
│   ├── __init__.py
│   ├── pipeline.py
│   └── evaluation.py
├── notebooks/
│   └── 00_baseline.ipynb
├── configs/
│   └── baseline.yaml
├── experiments/
│   └── experiment_log.md
├── docs/
│   ├── architecture.md
│   ├── compliance.md
│   └── submission_checklist.md
├── tests/
│   └── test_smoke.py
└── submission/
    ├── writeup_draft.md
    └── video_script.md'''
        files = [RepoFile(path="README.md", purpose="Project overview, setup, usage, and reproduction instructions."), RepoFile(path="docs/compliance.md", purpose="Rules extracted from competition context and risk checklist."), RepoFile(path="docs/submission_checklist.md", purpose="Final checklist for required assets and deadlines."), RepoFile(path="experiments/experiment_log.md", purpose="Experiment tracking table with hypothesis and outcome."), RepoFile(path="src/project_name/pipeline.py", purpose="Main reusable pipeline instead of one-off notebook code."), RepoFile(path="tests/test_smoke.py", purpose="Basic test proving the repo runs after clone."), RepoFile(path="submission/writeup_draft.md", purpose="Draft text for Kaggle Writeup or final report.")]
        self.trace.add("Repo Architect Agent", f"Designed repo scaffold with {len(files)} key generated file(s).")
        return RepoPlan(tree=tree, files=files)
