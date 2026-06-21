from __future__ import annotations
from medalmind.models import AgentTrace, CompetitionBrief, RiskReport, RoadmapStep

class StrategyAgent:
    def __init__(self, trace: AgentTrace): self.trace = trace
    def run(self, text: str, brief: CompetitionBrief, risks: RiskReport) -> list[RoadmapStep]:
        steps = [
            RoadmapStep(title="Baseline scaffold", actions=["Create repo structure with src, tests, docs, configs, notebooks, and submission folders.", "Add a minimal runnable baseline and smoke test."], success_signal="A fresh clone can run tests and produce an example output."),
            RoadmapStep(title="Validation and scoring plan", actions=["Write down the metric or judging rubric.", "Create a local validation/evaluation script or rubric checklist."], success_signal="Every experiment has a comparable score or qualitative evaluation note."),
            RoadmapStep(title="Experiment loop", actions=["Create experiment configs with hypothesis, change, expected impact, and result.", "Track failed experiments as well as successful ones."], success_signal="The next experiment is obvious from the current results."),
            RoadmapStep(title="Compliance pass", actions=["Run secret scanning and check external data/tool licenses.", "Confirm submission format, deadline, team size, and required attachments."], success_signal="No high-risk compliance item remains open."),
        ]
        if "writeup" in text.lower() or "video" in text.lower():
            steps.append(RoadmapStep(title="Submission storytelling", actions=["Create architecture diagram, demo script, cover image, and project writeup.", "Record a concise video showing problem, architecture, demo, build, and security."], success_signal="The submission page checklist can be completed without improvising assets."))
        self.trace.add("Strategy Agent", f"Built a {len(steps)}-step iteration roadmap.")
        return steps
