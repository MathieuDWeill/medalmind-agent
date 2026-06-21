from __future__ import annotations
import re

SECRET_PATTERNS = {
    "OpenAI/GitHub-like token": re.compile(r"\b(?:sk-|ghp_|github_pat_|AIza)[A-Za-z0-9_\-]{12,}"),
    "AWS access key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "Generic assignment secret": re.compile(r"(?i)(api[_-]?key|password|secret|token)\s*=\s*['\"][^'\"]+['\"]"),
}

def scan_for_secret_patterns(text: str) -> list[str]:
    return [label for label, pattern in SECRET_PATTERNS.items() if pattern.search(text)]
