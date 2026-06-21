# Security and compliance

MedalMind is designed to help competitors submit responsibly, not to bypass competition rules.

## Current controls

- Secret-pattern scan for common API keys and tokens.
- `.env.example` pattern, with `.env` ignored.
- Human review required before using generated repository scaffolds.
- Competition rules are surfaced as checklist items.
- No automatic submission to Kaggle.
- No private code sharing.
- No claim that the tool guarantees wins or leaderboard performance.

## Future controls

- Git pre-commit secret scanner.
- External dataset license registry.
- Kaggle rule diffing when rules change.
- Team-safe export mode.
