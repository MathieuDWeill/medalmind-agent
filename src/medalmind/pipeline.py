from __future__ import annotations
from medalmind.agents.compliance import ComplianceAgent
from medalmind.agents.documentation import DocumentationAgent
from medalmind.agents.parser import CompetitionParserAgent
from medalmind.agents.repo_architect import RepoArchitectAgent
from medalmind.agents.strategy import StrategyAgent
from medalmind.models import AgentTrace, PipelineResult
from medalmind.security import scan_for_secret_patterns

def run_pipeline(raw_context: str) -> PipelineResult:
    trace = AgentTrace()
    trace.add("Intake", f"Received {len(raw_context)} characters of competition context.")
    secret_findings = scan_for_secret_patterns(raw_context)
    if secret_findings:
        trace.add("Security", f"Detected {len(secret_findings)} possible secret pattern(s) in input.")
    else:
        trace.add("Security", "No obvious secret patterns detected in pasted context.")
    brief = CompetitionParserAgent(trace).run(raw_context)
    risks = ComplianceAgent(trace).run(raw_context, brief, secret_findings)
    roadmap = StrategyAgent(trace).run(raw_context, brief, risks)
    repo_plan = RepoArchitectAgent(trace).run(brief, risks, roadmap)
    readme = DocumentationAgent(trace).run(brief, risks, roadmap, repo_plan)
    trace.add("Packager", "Prepared generated files, README, roadmap, and audit trail.")
    return PipelineResult(brief=brief, risk_report=risks, repo_plan=repo_plan, roadmap=roadmap, generated_readme=readme, trace=trace)
