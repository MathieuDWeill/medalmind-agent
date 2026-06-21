# MedalMind: Competition-to-Repo Agent for Kaggle Builders

MedalMind is a multi-agent system that turns messy Kaggle competition context into a compliant, reproducible, iteration-ready project repo. It extracts requirements, detects compliance risks, proposes a strategy roadmap, generates a project scaffold, and packages documentation assets.

The central problem is that Kaggle builders often start with scattered information: overview pages, rules, discussions, public notebooks, deadlines, deliverables, and code fragments. Missing a rule or failing to structure experiments can waste days. MedalMind makes the first step of a competition systematic.

The agent pipeline contains specialized agents: a parser for competition context, a compliance agent for rules and risks, a strategy agent for the iteration roadmap, a repo architect agent for structure, and a documentation agent for README/writeup assets. An MCP-style local server exposes analysis, repo generation, and zip generation tools.

The project demonstrates multi-agent design, tool use, security features, deployability, and CLI skills. It is intentionally local-first and deterministic for reproducible judging.
