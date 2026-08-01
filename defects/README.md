# defects/ — Defect Management Standards

## Purpose
The standards for defects and root-cause analysis: how issues are classified, reported, de-duplicated,
localized, and driven to permanent knowledge. Client defects live in Jira + `clients/<name>/defects/`; this
folder governs *how* defects are handled.

## Responsibilities
- Define the **severity & priority taxonomy** (aligned with `config/severity-taxonomy.yaml`) and the
  **defect lifecycle** (new → triaged → confirmed/needs-verification → filed → resolved → verified).
- Define the **bug-report standard** (repro, expected vs actual, environment, evidence, confidence) and the
  **RCA standard** (correlate execution + proxy + crash + logs to localize UI vs API vs data vs config).
- Define **de-duplication** rules and how confirmed recurring defects are **promoted** into the Knowledge
  Base's `failure-patterns`/`module-invariants`.

## Expected files
- `bug-report-standard.md`
- `root-cause-analysis-standard.md`
- `severity-priority.md` (references `config/severity-taxonomy.yaml`)
- `defect-lifecycle.md`
- `dedup-and-promotion.md`

## Extension points
- New evidence source for RCA (e.g. a new observability MCP) → add correlation rules here and to the
  Proxy/Crash/Execution skills.
- Root-Cause-Prediction plugin consumes these standards + KB failure-patterns.

## Conventions
No fabricated severity: unconfirmed/unreproduced → **needs-verification**, not High. One defect per report.
Severity = impact × likelihood from the user's perspective. Verified-working results are retained too — they
carry regression value.
