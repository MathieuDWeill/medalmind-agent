# Architecture

MedalMind is structured as a deterministic local multi-agent pipeline so judging and demos are reproducible.

```text
Raw competition context
  ↓
Security scan
  ↓
Competition Parser Agent
  ↓
Rules & Compliance Agent
  ↓
Strategy Agent
  ↓
Repo Architect Agent
  ↓
Documentation Agent
  ↓
MCP-style repo writer / zip packager
```

The production direction is to add live ingestion tools: Kaggle URL fetch, discussion summarization, notebook parser, GitHub importer, and experiment tracker.
