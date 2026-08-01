# reports/ — Reporting Standards & Emitted Reports

## Purpose
Defines what a framework report must contain and how evidence is attached, and serves as the default
emission location for run-time reports (execution, coverage, release-readiness). Reports are the audit trail
that makes the framework's conclusions defensible.

## Responsibilities
- Define **report standards**: the default output structure (summary → evidence → analysis → recommendation
  → confidence → open questions), required traceability keys, and evidence-linking rules.
- Specify the **evidence layout** (screenshots, logs, HAR, traces, crash reports) and how reports reference
  it without embedding secrets.
- Provide the emission location; per-client runs write to `clients/<name>/reports/` (runtime output is
  gitignored/archived, not committed to the framework).

## Expected files
- `report-standards.md` — structure, required sections, confidence + unknowns mandatory.
- `evidence-standards.md` — evidence types, naming, retention, redaction.
- Runtime outputs (generated): `execution/`, `coverage/`, `release-readiness/` under the client folder.

## Extension points
- New report type from a plugin → add a template (`templates/`) + a standards note here; keep the default
  structure.
- Dashboards/export formats (JUnit, HTML, SARIF) are added as emitters without changing report content rules.

## Conventions
Every report states its **confidence** and **open questions/unknowns**. Reports never assert a release is
"ready" — the Release Quality report is a **recommendation** with evidence; a human signs off.
