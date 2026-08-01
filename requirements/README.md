# requirements/ — Requirement Analysis Standards

## Purpose
The standards and reference method for turning raw requirements (from Jira, specs, Figma, or verbal asks)
into a **testable foundation**. Client requirements themselves live in the system of record (Jira) and the
client folder; this folder governs *how* the framework analyzes them.

## Responsibilities
- Define the **acceptance-criteria standard** (Given/When/Then, verifiable, unambiguous).
- Define the **requirement gap-analysis** method: missing states, undefined edges, silent behaviors,
  permission/role impacts, non-functional expectations (perf/security/a11y/l10n) — surfaced as **Unknowns**,
  not guessed.
- Define **testability review**: is each requirement observable and verifiable? If not, flag it.

## Expected files
- `acceptance-criteria-standard.md`
- `gap-analysis-method.md`
- `testability-checklist.md`
- `requirement-quality-bar.md`

## Extension points
- New non-functional dimension (e.g. sustainability, privacy) → add its check to `gap-analysis-method.md`
  and the requirement-review template.
- Alternative requirement source → a mapping note; the analysis method is source-independent.

## Conventions
Analysis is evidence-based against the actual requirement text and design; ambiguity becomes an **open
question**, never an invented expected behavior. Output feeds Test Strategy and Test Case Generation.
