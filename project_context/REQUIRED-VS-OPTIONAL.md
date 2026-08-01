# Required vs Optional Project Files

Exactly what a `clients/<name>/` project must contain vs. what is optional — and what is **inherited** from
the framework (and therefore must **not** be recreated per client). This is the contract that keeps the
framework/project boundary clean.

## Inherited from AI-QA-Framework (DO NOT copy or edit per client)
`CLAUDE.md` governance · `.claude/skills/*` (the agents + orchestrator) · `prompts/*` · `templates/*` ·
`testing_strategy/*` · `automation/*` standards · `integrations/*` adapter contracts + routing ·
`knowledge/*` **standards & patterns** · `config/*` **defaults** · `source_code/*`. A client consumes these;
it never forks them.

## Client project structure
```
clients/<name>/
  project_context/        [REQUIRED]
  config/                 [REQUIRED]
  knowledge/              [REQUIRED] (may start minimal)
  test_cases/             [OPTIONAL — generated as QA runs]
  reports/                [OPTIONAL — emitted at runtime]
  defects/                [OPTIONAL — populated as defects are found]
```

## Required files
| File | Purpose | Blocker if missing? |
|------|---------|---------------------|
| `project_context/project-context.md` | Project info, business rules, roles/permissions, environments, SoR links | **Yes** — agents cannot reason safely without it |
| `project_context/technology-stack.md` | Platforms, frameworks, tooling, test-ids, devices | **Yes** for UI/automation work |
| `config/` overrides | MCP endpoints + credential refs; enabled skills/plugins; gate/severity tweaks | **Yes** (at least MCP endpoints) |
| `config/mcp-status.md` | Which capabilities are connected vs gaps | Recommended |
| `knowledge/` seed | Architecture, known issues, release history (min set) | Required to exist; content may be minimal |

### Required *content* within project-context (the eight inputs)
Project information · Technology stack · Jira · GitHub · Figma · API documentation · Business rules ·
Environment information. Each Required field is either filled or explicitly `UNKNOWN — <reason>`.

## Optional files
| File | Purpose |
|------|---------|
| `knowledge/{previous-bugs,failure-patterns,module-invariants,regression-lessons,decision-history}/` | Deeper memory; grows over time |
| `test_cases/<feature>/` | Generated cases + traceability (or Zephyr-linked) |
| `reports/**` | Execution, coverage, change-impact, crash, network, release, orchestration outputs |
| `defects/defect-log.md` + `defects/<id>.md` | Local defect records (mirror/link to tracker) |
| `config/pipelines.md` | Named orchestration pipelines (PR-gate, hotfix, full-regression) |

## Not allowed in a client folder
- Copies or edits of framework skills, prompts, templates, standards, or governance.
- Secrets/credentials (values). References only.
- Client/domain logic that belongs in the framework — if it's reusable, generalize the framework instead.

## Handling missing Required items
A missing Required field is **not** silently defaulted. It is recorded as an **Unknown** in project context;
every agent surfaces it in its Confidence Report as a blocker/assumption, and the Orchestrator/Release
Quality lower confidence accordingly. Fill it or accept the reduced-confidence, explicitly-flagged coverage.
