from __future__ import annotations
from medalmind.models import AgentTrace, CompetitionBrief, RiskItem, RiskReport

class ComplianceAgent:
    def __init__(self, trace: AgentTrace):
        self.trace = trace
    def run(self, text: str, brief: CompetitionBrief, secret_findings: list[str]) -> RiskReport:
        lower = text.lower(); high=[]; medium=[]; low=[]
        if secret_findings:
            high.append(RiskItem(title="Possible secret leakage", detail=f"Detected: {', '.join(secret_findings)}. Remove before publishing."))
        if "api keys" in lower or "password" in lower:
            medium.append(RiskItem(title="Secrets warning", detail="Competition text mentions API keys/passwords. Add secret scanning and .env.example."))
        if "youtube" in lower and "video" in lower:
            medium.append(RiskItem(title="Video required", detail="Prepare a public YouTube video under the stated limit."))
        if "writeup" in lower:
            medium.append(RiskItem(title="Writeup required", detail="Create the Kaggle Writeup and keep it within the word limit."))
        if "external data" in lower:
            medium.append(RiskItem(title="External data/license risk", detail="Document every external dataset/tool and confirm it is reasonably accessible."))
        if "private sharing" in lower:
            medium.append(RiskItem(title="Team sharing risk", detail="Avoid sharing competition code privately outside the official team."))
        if "one (1) submission" in lower or "one submission" in lower:
            medium.append(RiskItem(title="Single submission limit", detail="Use a final checklist because only one final submission is allowed."))
        for item in ["README", "tests", "Dockerfile", "architecture diagram", "submission checklist"]:
            low.append(RiskItem(title=f"Add {item}", detail=f"Include {item} to improve reproducibility and judging clarity."))
        self.trace.add("Rules & Compliance Agent", f"Generated {len(high)} high, {len(medium)} medium, and {len(low)} low risk item(s).")
        return RiskReport(high=high, medium=medium, low=low)
