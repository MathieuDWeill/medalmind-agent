from __future__ import annotations
from pydantic import BaseModel, Field

class CompetitionBrief(BaseModel):
    title: str = "Unknown competition"
    objective: str
    recommended_track: str = "Freestyle"
    deadline: str = "Unknown"
    evaluation: str = "Unknown"
    deliverables: list[str] = Field(default_factory=list)
    judging_signals: list[str] = Field(default_factory=list)
    rules: list[str] = Field(default_factory=list)

class RiskItem(BaseModel):
    title: str
    detail: str

class RiskReport(BaseModel):
    high: list[RiskItem] = Field(default_factory=list)
    medium: list[RiskItem] = Field(default_factory=list)
    low: list[RiskItem] = Field(default_factory=list)

class RepoFile(BaseModel):
    path: str
    purpose: str
    content: str = ""

class RepoPlan(BaseModel):
    tree: str
    files: list[RepoFile]

class RoadmapStep(BaseModel):
    title: str
    actions: list[str]
    success_signal: str

class TraceEvent(BaseModel):
    agent: str
    message: str

class AgentTrace(BaseModel):
    events: list[TraceEvent] = Field(default_factory=list)
    def add(self, agent: str, message: str) -> None:
        self.events.append(TraceEvent(agent=agent, message=message))

class PipelineResult(BaseModel):
    brief: CompetitionBrief
    risk_report: RiskReport
    repo_plan: RepoPlan
    roadmap: list[RoadmapStep]
    generated_readme: str
    trace: AgentTrace
