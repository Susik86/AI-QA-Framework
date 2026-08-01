# v1.1 Punch List — "Complete & Self-Validating"

Prioritized remediation from `docs/REVIEW-v1.md`. Goal of v1.1: **close the spec-vs-substrate gap and make
the framework validate itself** — no new scope. **Not yet implemented** — this is the plan.

**Effort key:** S ≤ half-day · M ~1 day · L 2–3 days.
**Exit criteria for v1.1:** zero dangling references · CI green on link-check + lint · every folder has
content or is explicitly "reserved" · docs match reality.

---

## P0 — Blockers (must land for "v1 complete")

### PL-01 · Fill the `config/` policy substrate  · Effort M · Debt TD-1
The deep-merge/override model depends on these and they don't exist.
- Create: `config/defaults.yaml`, `severity-taxonomy.yaml`, `confidence-model.yaml`, `output-standards.yaml`,
  `retry-flaky-policy.yaml`, `mcp-routing.yaml` (align to `integrations/routing-rules.md`).
- **Acceptance:** every `config/*.yaml` cited by skills/templates/CLAUDE.md exists; example client overrides
  deep-merge cleanly over them.
- **Depends on:** none. **Do first** (many refs point here).

### PL-02 · Add a link/reference validator + CI gate  · Effort S · Debt TD-2
- Script (`source_code/common/` or `scripts/`) that scans skills/templates/docs/CLAUDE.md for `*.md`/`*.yaml`
  citations and fails on any path that doesn't resolve (framework-scope) or isn't a documented client-scope path.
- Wire into CI to run on every change.
- **Acceptance:** validator passes with **zero dangling references**; fails fast when one is introduced.
- **Depends on:** run after PL-01/03/04 create the targets (but build the checker first to measure progress).

### PL-03 · Fill referenced standards/methodology docs  · Effort L · Debt TD-1
Create the README-only stubs' actual content:
- `testing_strategy/`: `risk-based-testing.md`, `entry-exit-criteria.md`, `coverage-model.md` (or under test_cases),
  `regression-strategy.md`, `test-types/{functional,api,mobile,web,performance,security,accessibility,localization,compatibility,exploratory}.md`.
- `automation/`: `standards.md`, `locator-strategy.md`, `page-object-model.md`, `fixtures-and-test-data.md`,
  `environment-management.md`, `evidence-collection.md`, `retry-policy.md`, `flaky-test-policy.md`,
  `self-healing.md`, `automation-review-rules.md`.
- `requirements/`: `acceptance-criteria-standard.md`, `gap-analysis-method.md`, `testability-checklist.md`.
- `defects/`: `bug-report-standard.md`, `root-cause-analysis-standard.md`, `severity-priority.md`,
  `defect-lifecycle.md`, `dedup-and-promotion.md`.
- `test_cases/`: `test-case-standard.md`, `traceability-model.md`, `coverage-model.md`.
- `reports/`: `report-standards.md`, `evidence-standards.md`.
- **Acceptance:** every doc cited in §3.1 of the review exists and is consistent with CLAUDE.md + templates.
- **Depends on:** none (can parallelize by folder).

### PL-04 · Resolve the `prompts/` layer  · Effort M · Debt TD-1
Decide one model and apply it:
- **Option A (recommended):** extract each agent's reasoning into `prompts/<name>.md` (single source) and
  have the SKILL.md reference it; **or**
- **Option B:** delete `prompts/` and remove all `prompts/*` references from the 11 skills.
- **Acceptance:** no skill references a non-existent prompt; reasoning has exactly one home.
- **Depends on:** decision recorded in `docs/EXTENDING.md`.

### PL-05 · Decide & align the executable story (`source_code/`)  · Effort S (decision) / L (thin build) · Debt TD-3
- Choose: (a) **reposition v1** — mark `source_code/` and adapter/runner docs "specification; engine = Claude
  + skills; not implemented in v1"; or (b) **thin implement** RAG retrieval + one adapter + one runner.
- **Acceptance:** docs and reality match; no doc claims a runnable component that doesn't exist.
- **Depends on:** product decision.

## P1 — High value (land in v1.1 if capacity allows)

### PL-06 · De-duplicate skills (families + locations)  · Effort M · Debt TD-5
- Retire or clearly namespace the older global `~/.claude/skills/qa-*` set; make root `skills/` a generated
  index of `.claude/skills/` (or drop the catalog duplication).
- **Acceptance:** one authoritative skill family; catalog cannot drift from runnable skills.

### PL-07 · Skill & template lint in CI  · Effort M · Debt TD-2
- Validate: frontmatter schema, `name == folder`, required SKILL.md sections present, template has all 9
  Standard-Output-Contract sections, semver present.
- **Acceptance:** lint runs in CI; a malformed skill/template fails the build.
- **Depends on:** PL-02 (shares CI harness).

### PL-08 · Framework `VERSION` + `CHANGELOG.md` + compatibility note  · Effort S · Debt (docs)
- Add top-level `VERSION` (1.1.0) and `CHANGELOG.md` tying phases/artifacts; note skill/template/adapter
  semver compatibility.
- **Acceptance:** version + changelog exist; referenced from README.

## P2 — Hardening / cleanup (nice to have in v1.1; else defer to v2.0)

### PL-09 · Collapse root/client folder-name collision  · Effort M · Debt TD-7
- Move framework-standard homes out of root names that collide with client instance folders (e.g. root
  `requirements/ defects/ test_cases/ reports/` → `docs/standards/…` or into `testing_strategy/`); update refs.
- **Acceptance:** no top-level folder name means two different things; refs updated; link-check green.
- **Note:** touches many references — do **after** PL-02 exists to catch breakage.

### PL-10 · Migrate seeded KB bullets → atomic entries  · Effort M · Debt TD-6
- Split the seed standards embedded in `knowledge/*/index.md` into atomic `std-*/pat-*` files per
  `entry-schema.md`; keep index as a pointer list.
- **Acceptance:** each seed standard is an atomic, retrievable entry; indexes link to them.

### PL-11 · Add `project-context.schema.md` + `loader-rules.md`  · Effort S · Debt (contract)
- Formalize the contract the templates imply (fields, types, required/optional, resolution order).
- **Acceptance:** schema exists; `REQUIRED-VS-OPTIONAL.md` + templates reference it.

---

## Suggested sequence
1. **PL-02** (build the checker first — it measures everything else).
2. **PL-01** → **PL-03** → **PL-04** (fill the substrate; checker turns green folder-by-folder).
3. **PL-05** (align docs to reality).
4. **PL-08**, **PL-07**, **PL-06** (versioning + lint + de-dup).
5. **PL-09 / PL-10 / PL-11** (cleanup; PL-09 only after link-check exists).

## Definition of Done (v1.1)
- [ ] Link/reference validator + skill/template lint pass in CI (zero dangling refs).
- [ ] All §3.1 referenced files exist and are consistent with CLAUDE.md + templates.
- [ ] `prompts/` resolved (single source of reasoning).
- [ ] `source_code/` docs match reality (repositioned or thin-implemented).
- [ ] One authoritative skill family; catalog auto-derived.
- [ ] `VERSION` + `CHANGELOG.md` present.
- [ ] Re-review score target: **≥ 90 / 100**.
