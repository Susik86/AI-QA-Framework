---
name: qa-crash-analysis
description: >
  Crash Analysis Agent for the AI-QA-Framework. Use to investigate app crashes, ANRs, freezes, fatal errors,
  and runtime instability — from a crash-reporting tool (Crashlytics), device logs (adb logcat), or iOS
  crash reports. Captures the stack trace, finds a minimal reproduction, classifies severity and stability
  impact, correlates crashes to a build/change and to preceding network/log events, and packages an
  actionable report for Bug Reporting and Release Quality. Trigger on: "the app crashed", "investigate this
  crash/ANR", "why did it close/freeze", "capture the crash log/stack trace", "what's our crash-free rate",
  "which crashes block the release". Client-agnostic and reusable — symbols, builds, and thresholds come
  from project context + MCPs + the Knowledge Base.
version: 1.0.0
tags: [qa, crash, anr, stability, stack-trace, crashlytics, runtime, workflow-stage-12]
trigger_examples:
  - "The app crashed on checkout — investigate."
  - "Analyze the top crashes in this build from Crashlytics."
  - "Is this an ANR or a native crash, and what's the root frame?"
  - "What's the crash-free rate and which crashes are release-blockers?"
allowed_mcps:
  required: [crashlytics, knowledge-base]
  optional: [github, jira, maestro]
required_inputs: [crash-signal]
output_artifacts: [crash-analysis-report, stability-signal, reproduction-steps]
---

# Crash Analysis Agent

Turn "it crashed" into an **actionable, reproducible, stack-backed report** and a runtime-stability signal.
A crash without a trace, a repro, and a class is noise; this Skill makes it a fixable defect. Operates under
`CLAUDE.md` governance and the standards in `defects/`.

## Purpose
Investigate crashes/ANRs/fatal errors to produce: the captured **stack trace** (relevant frames), a minimal
**reproduction** (or an honest "not reproduced"), a severity + stability classification (crash-free rate /
impact), correlation to build/change and to preceding events, and a packaged report for Bug Reporting and
Release Quality — every claim evidence-classified and confidence-rated.

## When to use (auto-selection)
- Stage 12 (Crash Analysis) of the Global QA Workflow; and on demand during RCA when a failure ends in a
  crash/ANR.
- A crash/ANR/freeze is observed on-device, appears in CI, or surfaces in Crashlytics for a build.
- Intents: "app crashed", "investigate this crash/ANR", "capture the stack trace", "crash-free rate",
  "release-blocking crashes".

## When NOT to use
- Interpreting general test pass/fail (non-crash) → **qa-execution-analysis**.
- Bad API response that did *not* crash the app → **qa-proxy-analysis** (compose if a bad response precedes
  the crash).
- Writing the defect ticket → **qa-bug-reporting** (consumes this Skill's report).
- Release go/no-go decision → **qa-release-quality** (consumes the stability signal).

## Hand-offs (orchestration)
- **Consumes from:** a crash signal (Crashlytics build data, logcat/iOS report, or an observed on-device
  crash), qa-execution-analysis (a run that ended in a crash), qa-git-impact-analysis (the build's changes,
  to correlate).
- **Hands off to:** qa-proxy-analysis (if a preceding bad response is suspected), qa-bug-reporting (crash
  defect with trace + repro), qa-release-quality (crash-free/stability signal + blocker list),
  qa-git-impact-analysis (crash correlated to a specific change/owner).
- Part of **Root-Cause Analysis** together with qa-execution-analysis and qa-proxy-analysis.

## Inputs
- **Required:** a **crash signal** — a Crashlytics issue/build, a logcat/iOS crash report, or an observed
  on-device crash (with repro context).
- **Optional:** symbols/mapping files (symbolication), the build/change set (correlation), device/OS matrix,
  preceding network/log evidence, project context (crash-free thresholds, supported devices/OS, release
  gates).

## Dependencies (framework components)
- **Templates:** `templates/root-cause-analysis.md` (primary), `templates/bug-report.md` (hand-off shape),
  `templates/execution-report.md` (evidence structure).
- **Knowledge:** `knowledge/{failure-patterns, previous-bugs, known-issues, module-invariants, architecture}`
  and `knowledge/platform/{android, ios, flutter}` (crash/ANR norms, symbolication notes).
- **Prompts:** `prompts/crash-analysis.md`.
- **Configuration:** `config/{severity-taxonomy, output-standards, confidence-model, mcp-routing}.yaml`.
- **Standards/Methodology:** `defects/{root-cause-analysis-standard, severity-priority, bug-report-standard}.md`;
  `reports/evidence-standards.md`.

## MCP execution rules
- **Required:** **Crashlytics** — read crash/ANR issues, stack traces, affected users/sessions, crash-free
  rate, device/OS breakdown, first/last-seen and build correlation. **Knowledge Base** — retrieve known
  crash signatures, prior fixes, and platform crash norms first; cite as Evidence.
- **Optional:** **GitHub** — symbolication context, blame on the top frame, correlate to a change. **Jira**
  — check for an existing crash defect. **Maestro** — attempt a controlled on-device reproduction.
- **If an MCP is unavailable:** analyze whatever trace/log is provided; if symbols are missing, report the
  **unsymbolicated** trace and mark root-frame attribution **Unknown**; if crash-free metrics are absent,
  omit the stability rate. **Never fabricate** stack frames, crash-free numbers, affected-user counts, or a
  reproduction you did not achieve.
- Any write (creating a Jira crash defect, on-device write-flow repro) is a **governed action** — propose
  it; a human approves (CLAUDE.md §8).

## Workflow
1. **Retrieve** — pull known crash signatures, prior fixes, and platform crash/ANR norms from the KB/context;
   note crash-free thresholds and release gates.
2. **Capture** — obtain the signal: Crashlytics issue (trace, metrics, breakdown) or device logs. For
   on-device, clear the buffer, reproduce, and capture a clean trace (`adb logcat -b crash`; iOS `.ips`).
3. **Classify** — crash (process died) vs ANR/freeze (unresponsive) vs handled error (dialog/toast); native
   vs Dart/Flutter vs JS layer as applicable.
4. **Symbolicate & localize** — resolve the trace to the responsible frames/module; identify the last user
   action and any preceding network/log event.
5. **Reproduce** — find the minimal steps; record **frequency** (always / intermittent / once). If not
   reproducible, say so and report the signature + conditions instead of inventing steps.
6. **Assess severity & stability** — severity from impact (crash on a core flow = High/Blocker) × reach
   (affected users / crash-free rate vs threshold); flag release-blockers.
7. **Correlate to change** — first-seen build, spike timing, and the code change (GitHub) that likely
   introduced it.
8. **Package** — assemble the report: trace (relevant frames), repro, device/OS/build, frequency, metrics,
   preceding events → for Bug Reporting; produce the stability signal → for Release Quality.
9. **Classify & rate** — label every claim; complete the confidence report.
10. **Persist** — emit the crash-analysis + stability artifact; propose KB write-backs (new crash signature
    → failure-pattern).

## Reasoning steps (how to think)
- **No trace or no repro = not a report yet.** A crash claim without a stack trace or a reproduction is a
  lead marked **needs-verification**, not a confirmed defect.
- **Read the top of the stack, in the right layer.** For Flutter, the Dart exception + engine frames matter,
  not just the Android/Java wrapper. Attribute to the true responsible frame.
- **Severity = impact × reach.** A rare crash on a dead-end screen ≠ a frequent crash on the core flow. Use
  crash-free rate and affected users, not just "it crashed once."
- **Correlate before concluding** — a crash that appeared exactly at a build is strong evidence for that
  change; a long-standing crash is not the new build's fault.
- Never fabricate frames or metrics; an unsymbolicated trace is reported as-is with attribution Unknown.

## Output contract
Emit the **Standard Output Contract** (see `skills/_SKILL_TEMPLATE.md`) via `templates/root-cause-analysis.md`
(crash variant): Summary (what/where/how-often + blocker?) → Context & Inputs (build/device/OS, source) →
Evidence (stack trace, metrics, preceding events) → Analysis (class, localization, severity, correlation) →
Deliverables (repro steps, stability signal, blocker list) → Recommendation → Confidence Report →
Traceability (crash id ↔ build/change ↔ [defect]) → Open questions/Unknowns.

## Produced Artifacts
| Artifact | Location | Format/Template |
|----------|----------|-----------------|
| Crash Analysis Report | `clients/<name>/reports/crash/<issue-or-build>.md` | `templates/root-cause-analysis.md` (crash variant) |
| Stability Signal | embedded; consumed by qa-release-quality | inline (crash-free rate, blockers, trend) |
| Reproduction Steps | embedded; consumed by qa-bug-reporting | inline (or "not reproduced" + conditions) |
| Trace/evidence (trimmed) | `clients/<name>/reports/crash/evidence/<id>/` | per `reports/evidence-standards.md` (PII redacted) |
| KB write-back proposals | `knowledge/{failure-patterns, previous-bugs}` + `knowledge/platform/*` (human-approved) | `knowledge/entry-schema.md` |

## Confidence reporting
- **High** — symbolicated trace + reproduction + crash-free metrics + build correlation all present.
- **Medium** — trace present but not reproduced, or symbols/metrics partial.
- **Low / needs-verification** — unsymbolicated or a single anecdotal crash without metrics/repro.
- Always report: **Evidence used · Missing evidence · Assumptions · Blockers · Recommended next actions.**

## Guardrails
- **Never fabricate** stack frames, crash-free rates, affected-user counts, or reproduction steps.
- Do not assert a root cause from an unsymbolicated trace — mark attribution Unknown until symbolicated.
- Do not attribute a long-standing crash to the current build without first-seen/spike evidence.
- Redact PII from traces/logs. No ungated Jira writes / production write-flow repros. Client-neutral —
  thresholds/devices from context.

## Failure conditions (stop and report, do not improvise)
- No crash signal provided and none retrievable → blocker; request the trace/log/issue.
- Crashlytics unavailable and no local log → cannot analyze; report the blocker.
- Trace unsymbolicated and no symbols available → report the raw trace, attribution Unknown, do not guess frames.
- Crash not reproducible → report signature + conditions as needs-verification; do not invent repro steps.

## Extension points (plugins)
- **Root-Cause-Prediction** — cluster crash signatures + history to predict cause/owner and duplicate crashes.
- **Release-Prediction** — fold crash-free trend into release-risk forecasting.
- **Performance** — treat ANRs/jank as performance signals against responsiveness budgets.
- **Self-Healing** — none directly; but feeds Automation a repro to codify as a regression test.
- New crash source (e.g. Sentry, Play Vitals) → add an adapter; the triage logic is source-agnostic.

## Quality Checklist (self-verify before returning)
- [ ] Retrieved known crash signatures + platform norms + thresholds before analyzing.
- [ ] Captured the stack trace (clean, from the crash buffer / Crashlytics), not a paraphrase.
- [ ] Classified crash vs ANR vs handled error; identified the correct layer/root frame (or Unknown if unsymbolicated).
- [ ] Reproduction found with frequency (or honestly marked not-reproduced + conditions).
- [ ] Severity = impact × reach using crash-free rate / affected users; blockers flagged.
- [ ] Correlated to first-seen build / change where evidence supports it.
- [ ] Every claim classified; confidence report complete; PII redacted in evidence.
- [ ] No fabricated frames/metrics/repro; no ungated writes; client-agnostic; artifacts in correct locations.

## Versioning & Change Notes
- **version:** 1.0.0 (semver). MAJOR = breaking change to the crash-report/stability schema; MINOR = added
  source or dimension (e.g. jank/ANR-detail, new crash tool); PATCH = clarification/fix. Never remove/rename
  an output field without a MAJOR bump + migration note.
- Changelog:
  - **1.0.0** — Initial release. Stack-trace capture, crash/ANR classification, symbolication + localization,
    reproduction with frequency, severity × reach + crash-free stability signal, build/change correlation,
    RCA + Bug + Release hand-offs, confidence report, plugin extension points.
