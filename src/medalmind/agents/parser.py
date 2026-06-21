from __future__ import annotations
import re
from medalmind.models import AgentTrace, CompetitionBrief

class CompetitionParserAgent:
    def __init__(self, trace: AgentTrace):
        self.trace = trace

    def run(self, text: str) -> CompetitionBrief:
        lower = text.lower()
        title = self._title(text)
        deadline = self._deadline(text)
        deliverables = self._deliverables(lower)
        judging = self._judging(lower)
        rules = self._rules(lower)
        evaluation = "Hackathon rubric" if "rubric" in lower or "writeup" in lower else "Metric not detected"
        objective = self._objective(text)
        track = "Agents for Business" if "business" in lower and "revenue" in lower else "Freestyle"
        self.trace.add("Competition Parser Agent", f"Extracted title, objective, {len(deliverables)} deliverables, and deadline.")
        return CompetitionBrief(title=title, objective=objective, recommended_track=track, deadline=deadline, evaluation=evaluation, deliverables=deliverables, judging_signals=judging, rules=rules)

    def _title(self, text: str) -> str:
        for line in text.splitlines():
            clean = line.strip(" #")
            if len(clean) > 8 and any(w in clean.lower() for w in ["competition", "capstone", "kaggle", "project"]):
                return clean[:120]
        return "Kaggle competition project"

    def _deadline(self, text: str) -> str:
        match = re.search(r"(?:due|deadline|close|submissions are due).*?(\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec|July|June)\s+\d{1,2},?\s+\d{4}.*?)(?:\n|$)", text, re.I | re.S)
        if match:
            return " ".join(match.group(1).split())[:160]
        match = re.search(r"\b\d{1,2}:\d{2}\s*(?:AM|PM)?.{0,30}GMT[+\-]\d+", text, re.I)
        return match.group(0) if match else "Not detected"

    def _deliverables(self, lower: str) -> list[str]:
        checks = {"Kaggle Writeup":"writeup", "Media gallery / cover image":"media gallery", "YouTube video demo":"youtube", "Public project link or GitHub repo":"project link", "README and setup instructions":"readme", "Architecture diagram":"architecture", "Code repository":"code"}
        found = [label for label, token in checks.items() if token in lower]
        return found or ["Submission artifact", "Reproducible code", "Documentation"]

    def _judging(self, lower: str) -> list[str]:
        checks = [("Clear problem and value","problem"),("Technical implementation quality","technical implementation"),("Architecture and agent design","architecture"),("Documentation quality","documentation"),("Video clarity","video"),("Security and responsible tool use","security")]
        return [label for label, token in checks if token in lower] or ["Clear solution", "Working code", "Reproducible setup"]

    def _rules(self, lower: str) -> list[str]:
        checks = [("Do not include API keys or passwords","api keys"),("Respect external data accessibility and licensing","external data"),("Respect submission limits","submission limits"),("Avoid private sharing outside team","private sharing"),("Prepare winner documentation and source code","winner")]
        return [rule for rule, token in checks if token in lower]

    def _objective(self, text: str) -> str:
        lines = [l.strip() for l in text.splitlines() if len(l.strip()) > 60]
        for line in lines[:12]:
            if any(w in line.lower() for w in ["build", "create", "solve", "submission"]):
                return line[:350]
        return "Build a valid, well-documented Kaggle submission with reproducible code and clear value."
