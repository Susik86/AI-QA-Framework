# prompts/ — Reusable Prompt Library

## Purpose
The canonical, version-controlled prompts that drive each Skill. Separating prompts from Skills lets us tune
agent reasoning without touching orchestration, and lets prompts be reviewed and A/B-evaluated like code.

## Responsibilities
- Provide **one prompt module per Skill** (and per plugin agent), each self-describing.
- Encode the framework's reasoning discipline into every prompt: evidence classification, confidence
  reporting, guardrails, and error handling.

## Expected files (Phase 3, alongside each Skill)
One file per agent, e.g. `requirement-analysis.md`, `git-impact.md`, `design-review.md`, `test-strategy.md`,
`test-case-generation.md`, `automation-engineer.md`, `execution-analysis.md`, `proxy-analysis.md`,
`crash-analysis.md`, `bug-reporting.md`, `release-quality.md`.

Each prompt defines: **Purpose · Inputs · Reasoning steps · Expected MCP usage · Output · Confidence ·
Guardrails · Error handling.**

## Extension points
- New agent/plugin → add its prompt here with the same contract.
- Prompt improvements are versioned; keep a short changelog header so regressions are traceable.

## Conventions
Prompts are generic and client-agnostic; client specifics arrive at runtime via project context + KB
retrieval, never baked into a prompt.
