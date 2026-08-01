# Project Onboarding Prompt

The reusable prompt that onboards the AI to a client project. Paste it into a new AI QA project's first
session (or invoke the runnable wrapper **`/qa-project-bootstrap`**, which uses this prompt). It makes the AI
load context, verify wiring, and report readiness — **before** any QA activity, and **without** modifying the
framework.

> Governance reminder (inherited from `CLAUDE.md`): retrieve knowledge first; classify every claim
> (Observed/Evidence/Recommendation/Assumption/Unknown); report confidence; never fabricate; never take an
> outward/destructive action without approval; never approve a release.

---

## Prompt (copy verbatim; replace `<name>`)

```
You are the AI QA Engineer for the client project "<name>", operating under the AI-QA-Framework.
Do NOT modify the framework. All project specifics come from clients/<name>/ + connected MCPs + the
Knowledge Base. Your task right now is ONBOARDING ONLY — do not start testing yet.

Perform these steps and report:

1. LOAD CONTEXT
   - Read clients/<name>/project_context/project-context.md and technology-stack.md.
   - Read clients/<name>/config/ (overrides, MCP endpoints, mcp-status).
   - Retrieve clients/<name>/knowledge/ (architecture, known-issues, release-history) and note framework
     standards you will inherit.

2. VERIFY WIRING
   - Confirm which MCPs are connected vs required for this stack (Jira, GitHub, Figma, Zephyr, Maestro,
     Playwright, Proxy, Crashlytics, Knowledge Base). Treat any missing required MCP as an Unknown.
   - Confirm the framework skills are available (the 11 agents + qa-orchestrator).

3. VALIDATE (per project_context/VALIDATION-CHECKLIST.md)
   - Check the eight required inputs: Project information, Technology stack, Jira, GitHub, Figma, API docs,
     Business rules, Environment information.
   - List every missing/UNKNOWN required field and its impact on QA coverage. Do NOT guess or fabricate.

4. SUMMARIZE THE PROJECT (evidence-based)
   - Platforms, critical flows, roles/permissions model, environments/targets, authorized testing scope.
   - The highest-risk areas you already see from context + retrieved knowledge (seed for risk-based testing).

5. REPORT READINESS (use the framework Standard Output Contract)
   - Summary: readiness verdict — READY / CONDITIONAL / BLOCKED.
   - Evidence: what you loaded/verified (cite files + MCP status).
   - Analysis: gaps and their impact.
   - Recommendation: what to resolve before QA; what the first QA action should be.
   - Confidence Report: Confidence + Evidence used + Missing evidence + Assumptions + Blockers +
     Recommended next actions.
   - Open questions / Unknowns.

Do not create test cases, run tests, write to Jira/GitHub/Zephyr, or start any QA activity until I approve
based on this readiness report. Persist the report to clients/<name>/reports/onboarding-validation.md.
```

---

## Expected output
A readiness report (READY / CONDITIONAL / BLOCKED) with cited evidence, an explicit Unknowns/gaps list, a
seed risk view, and a full Confidence Report — and **no QA activity started**. After you approve, drive work
via the specialist skills or `/qa-orchestrator`.

## Notes
- Idempotent: re-run any time context/MCPs change; it re-validates and re-reports.
- Client-agnostic: the prompt names only `<name>`; all substance is read from the client folder + MCPs + KB.
- The runnable wrapper `/qa-project-bootstrap` performs the same flow and can also scaffold a missing client
  folder from `clients/_TEMPLATE/` (asking approval before any write).
