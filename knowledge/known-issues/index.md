# knowledge/known-issues/

**Purpose:** currently-known open defects, limitations, and accepted workarounds — so agents don't
re-report them and factor them into risk. **Scope:** **client**. **Retrieval tags:** known-issue, open,
workaround, <feature/module>. Used by Bug Reporting (dedupe), Test Strategy (risk), Release Quality.

## How this accrues
Seeded at onboarding from the tracker's open defects; kept current by ingestion. Each entry links its
tracker key and any workaround. When an issue is resolved, mark `status: deprecated` (don't delete —
preserve history). Starts empty for a greenfield product.
