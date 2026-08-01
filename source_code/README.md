# source_code/ — Executable Framework Implementation

## Purpose
The real, maintained code that makes the framework operational: the orchestration engine, MCP adapters, test
runners, the RAG layer, and the plugin host. Skills/prompts/templates define *what and how to think*;
`source_code/` provides the deterministic machinery that *executes and integrates*.

## Responsibilities
- **engine/** — the orchestrator: runs the Global QA Workflow, sequences stages → skills → MCPs, enforces
  governance gates (human-approval, evidence classing), and manages artifacts between stages.
- **adapters/** — executable MCP adapters implementing the `integrations/adapter-contract`.
- **runners/** — deterministic execution wrappers (Maestro/Playwright/API) invoked by CI with **no AI** —
  the "run-free" half of the author-once/run-free model.
- **rag/** — knowledge ingestion, indexing, retrieval, and promotion logic for `knowledge/`.
- **plugins/** — the plugin host + drop-in modules for future agents.
- **common/** — shared utilities: config resolution (framework⊕client deep-merge), evidence handling,
  logging, redaction, schema validation.

## Expected files (later phases)
Language-agnostic by design; a reference implementation (Python or TypeScript) chosen at Phase 6/7. Each
subfolder gets its own module structure, tests, and a README. Public interfaces are documented so agents and
CI call stable contracts.

## Extension points
- New adapter → `adapters/<system>/`. New runner → `runners/<tool>/`. New agent capability needing code →
  `plugins/<agent>/`. Engine exposes **hooks** (pre/post stage, on-gate, on-artifact) so plugins extend the
  workflow without editing the engine.

## Conventions
Deterministic and testable; the runners contain **no AI calls**. Config/secrets resolved via `common/`, never
hardcoded. Every module has unit tests; adapters have contract tests against the `integrations/` spec.
