# MedalMind 🏅

**Paste a Kaggle competition. Get an iteration-ready repo.**

MedalMind is a multi-agent system that turns messy Kaggle competition context — overview, rules, discussions, writeup requirements, notebook notes, and code snippets — into a structured project scaffold with a compliance checklist, risk report, experiment roadmap, README, and downloadable repo zip.

## Why this matters

Kaggle projects often fail before modeling begins: the context is scattered, rules and deadlines are easy to miss, notebooks become unmaintainable, and teams lose track of experiments. MedalMind acts like a competition operations agent: it reads the competition context, extracts what matters, warns about risks, and creates a clean repo so builders can iterate faster and submit responsibly.

## Demo flow

1. Paste a Kaggle competition brief, rules, discussions, and notes.
2. Run the MedalMind agent.
3. Review the extracted competition brief.
4. Inspect the rules and compliance risks.
5. Generate an iteration-ready repo scaffold.
6. Download the generated project zip.

## Agent architecture

```text
Competition Context
  ├─ Overview
  ├─ Rules
  ├─ Discussions
  ├─ Public notebooks / code notes
  └─ User constraints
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
Submission Packager Tool
```

## Course concepts demonstrated

| Required concept | Where shown |
|---|---|
| Agent / multi-agent system | `src/medalmind/agents/` |
| MCP-style tool server | `src/medalmind/mcp_server.py` |
| Security features | `src/medalmind/security.py`, `docs/security.md` |
| Deployability | Streamlit app, CLI, Dockerfile |
| Agent skills / CLI | `medalmind build --brief examples/capstone_brief.md --out generated/` |

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
streamlit run app.py
```

## CLI usage

```bash
medalmind analyze examples/capstone_brief.md
medalmind build examples/capstone_brief.md --out generated_repo
medalmind zip examples/capstone_brief.md --zip-out generated_repo.zip
```

## Safety stance

MedalMind does **not** promise to win Kaggle competitions. It helps participants structure their work, avoid missed requirements, document experiments, and prepare responsible submissions.

It warns about common risks: committed API keys, unclear external data license, private code sharing outside a team, missing required media/project links, invalid submission format, missing reproducibility instructions, and overclaiming results.
