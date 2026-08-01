# AI-QA-Framework — Production Readiness Review (v1 candidate)

- **Reviewer stance:** independent Principal QA Architect
- **Scope:** framework core (v1 candidate)
- **Method:** artifact audit (tree scan + dangling-reference grep) + design evaluation
- **Date:** 2026-07 (v1 candidate)
- **Companion:** remediation tracked in `docs/PUNCHLIST-v1.1.md`

---

## 1. Production Readiness Score: **78 / 100**
**Verdict:** a best-in-class design and specification with an **incomplete standards/config substrate** and
**no self-validation**. Production-ready **as a Claude-Code skill-driven QA system** once the
dangling-reference gap and link-validation are closed (~1–2 days). **Not yet** a standalone executable
platform — `source_code/` is specified, not built; docs currently over-promise executable adapters/runners.

| Dimension | Score | Note |
|---|---:|---|
| Architecture consistency | 92 | Clean layering, dependency direction, one coherent model |
| Folder organization | 78 | Root vs client same-name collision; 8 stub folders |
| Skill design | 90 | Uniform contract; minor prompts/ ambiguity |
| Knowledge organization | 85 | Strong RAG + promotion loop; seed-in-index vs atomic tradeoff |
| Template consistency | 95 | 12/12 realize the Standard Output Contract |
| MCP integration design | 90 | Capability-not-vendor; adapters spec-only |
| Bootstrap workflow | 88 | Clean; proven by the example client |
| Documentation completeness | 84 | Great human docs; references dangle; no CHANGELOG |
| Extensibility | 90 | Concrete plugin/adapter/hook paths |
| Maintainability | 66 | Weakest — dangling refs, no self-tests, two skill families |
| Reusability | 91 | Framework/client boundary excellent and demonstrated |
| Scalability | 82 | Scales conceptually; unvalidated at large scale |

## 2. Strengths
- Exceptional conceptual integrity — the same primitives (5 evidence classes, confidence block, Standard
  Output Contract, governance gates, author-once/run-free) recur identically across 13 skills, 12 templates,
  CLAUDE.md, and the KB. Reads as one product.
- Governance is threaded, not bolted on; traceable to `CLAUDE.md`.
- Framework/client boundary is real and **proven** by the example client (core provably untouched).
- Knowledge promotion loop (N≥2 / incident / invariant → failure-pattern + regression + retrieval-default)
  is a genuine differentiator.
- Vendor independence via adapter contract + routing matrix is well specified.
- Extensibility is concrete (plugin manifest, adapter contract, workflow hooks, versioning discipline).

## 3. Findings

### 3.1 Missing components (the #1 gap)
~**27 framework-level files are referenced but do not exist**; all 8 standards/config folders are
README-only stubs:
- **`config/`** policy files: `severity-taxonomy.yaml`, `confidence-model.yaml`, `mcp-routing.yaml`,
  `output-standards.yaml`, `retry-flaky-policy.yaml`, `defaults.yaml` — the machine-readable substrate the
  entire deep-merge/override model depends on is not instantiated.
- **`testing_strategy/`** (`risk-based-testing.md`, `entry-exit-criteria.md`, `test-types/*`),
  **`automation/`** (`standards.md`, `locator-strategy.md`, …), **`requirements/`** (`gap-analysis-method.md`),
  **`defects/`** (`bug-report-standard.md`, `root-cause-analysis-standard.md`, `severity-priority.md`,
  `defect-lifecycle.md`, `dedup-and-promotion.md`), **`test_cases/`** (`test-case-standard.md`,
  `traceability-model.md`, `coverage-model.md`), **`reports/`** (`report-standards.md`,
  `evidence-standards.md`).
- **`prompts/`** — all 11 agent prompt files.
- **`source_code/`** — spec-only (no engine/adapters/runners/rag code).
- No `project-context.schema.md` / `loader-rules.md` (templates are the de-facto contract).
- *Not real gaps:* `config/mcp-status.md`, `config/pipelines.md`, `reports/onboarding-validation.md` are
  **client-scoped** and correctly exist under `clients/example-project/`.

### 3.2 Architectural weaknesses
- **Governance is prompt-enforced only** — gates live in instructions, not in Claude Code hooks/permissions.
  Adherence rests on model compliance; enterprise "human-governed" needs a hard enforcement layer.
- **Docs over-promise the executable layer** — adapter/runner/engine described as runnable; none exist.
  Reposition v1 as a skill/prompt OS, or explicitly mark that layer "specified, not implemented."

### 3.3 Unnecessary complexity / simplification opportunities
- **Root vs client same-name folders** (`requirements/`, `defects/`, `test_cases/`, `reports/`) carry two
  meanings (framework standards vs client instances) → confusing. Fold root standards elsewhere
  (e.g. `docs/standards/` or into `testing_strategy/`).
- **`prompts/` layer duplicates SKILL.md reasoning** and is currently empty-but-referenced (worst case).
  Extract prompts (single source) or delete the layer + references.

### 3.4 Duplicate functionality
- **Two skill families + two locations** — the earlier lightweight global `~/.claude/skills/qa-*` set
  overlaps the framework's `qa-*-analysis` set; and the framework keeps both a root `skills/` catalog and
  `.claude/skills/` runnable copies → drift + "which do I invoke?" confusion.

### 3.5 Future maintenance risks
- **No self-validation** — no link-checker (dangling refs went undetected until this audit), no
  skill-frontmatter lint, no adapter contract tests, no template lint.
- **Custom YAML frontmatter keys** aren't read by Claude Code; a future strict loader could reject them.
- **KB seeded as bullets in `index.md`** vs atomic entry files (1 exemplar only) → weaker retrieval as it grows.
- **No framework-level version/CHANGELOG** or compatibility matrix.

## 4. Technical Debt register
| ID | Debt | Severity |
|---|---|---|
| TD-1 | ~27 dangling standards/config/prompt references | **High** |
| TD-2 | No self-validation (link/lint/contract tests) | **High** |
| TD-3 | `source_code/` spec-only vs docs implying runnable | Medium |
| TD-4 | Governance not machine-enforced | Medium |
| TD-5 | Dual skill families + dual skill locations | Medium |
| TD-6 | KB seeds in index.md not atomic | Low |
| TD-7 | Root/client same-name folders | Low |

## 5. Recommended Improvements (summary; full punch list in `PUNCHLIST-v1.1.md`)
- **High:** fill standards/config substrate; add link/reference validator; resolve prompts/ layer; decide
  the executable story.
- **Medium:** machine-enforce governance (hooks); de-duplicate skills; add skill/template lint; add
  VERSION + CHANGELOG.
- **Low:** collapse root/client folder collision; migrate KB seeds to atomic entries; add project-context schema.

## 6. Roadmap
**v1.1 — "Complete & self-validating"** (close gaps, no new scope): fill referenced files; link-checker +
lint in CI; resolve prompts/; reposition/thin-implement `source_code/`; VERSION + CHANGELOG; de-duplicate
skills. **Exit:** zero dangling references; CI green; every folder has content or is explicitly reserved.

**v2.0 — "Enforced & executable platform":** hard governance (hooks/permissions); executable engine +
adapters + runners + RAG index (atomic entries, embeddings); first plugins (Accessibility, API-Contract,
Security); scale hardening (parallel stages, 1k+ KB entries, multi-client concurrency, telemetry);
closed-loop learning (decision-history → Release-Prediction).

## 7. Bottom line
The design is a 90+; the deliverable is a **78** because the specification currently outruns its substrate
(empty referenced folders) and the framework does not validate itself. Both are mechanical to fix — complete
**v1.1** and this legitimately becomes a production-grade v1.
