# skills/ — QA Agent Catalog

The human-facing catalog of the framework's **QA agents**. The runnable, invocable Skills live at
`.claude/skills/<name>/SKILL.md` (Claude Code's official discovery path); each `SKILL.md` is simultaneously
the executable skill and its self-documenting spec. All Skills are stamped from the canonical authoring
standard in **`skills/_SKILL_TEMPLATE.md`** — same structure, output contract, and quality bar, so the set
behaves as one orchestratable QA operating system rather than separate prompts.

> Invoke a Skill as `/qa-<name>` when the AI-QA-Framework (or a client project that nests it) is the open
> project. Skills are client-agnostic; all specifics arrive at runtime via `clients/<name>/` context + MCPs
> + the Knowledge Base.

## Master coordinator
| Skill (`/invoke`) | Role | Required MCPs | Optional MCPs |
|-------------------|------|---------------|---------------|
| `qa-orchestrator` | Runs the **end-to-end** Global QA Workflow — plans applicable stages, invokes the 11 agents in order, threads artifacts, enforces governance gates, synthesizes a consolidated QA report + release recommendation. **Coordinates; never does the specialists' work; never approves a release.** | Knowledge | all (indirect, via the agents it invokes) |

Use `qa-orchestrator` for whole-pipeline outcomes ("run full QA on X"); invoke a single agent below directly
for a single activity.

## The 11 core agents (Global QA Workflow order)
| # | Stage | Skill (`/invoke`) | Required MCPs | Optional MCPs | Hands off to |
|---|-------|-------------------|---------------|---------------|--------------|
| 1 | Requirement Analysis | `qa-requirement-analysis` | Knowledge | Jira, Figma | Test Strategy, Test Case Gen |
| 2 | Git Impact Analysis | `qa-git-impact-analysis` | GitHub, Knowledge | Jira, Zephyr | Test Strategy, Automation, Release |
| 3 | Design Review | `qa-design-review` | Figma, Knowledge | Jira, Playwright, Maestro | Requirement, Test Strategy, Test Case Gen |
| 4 | Test Strategy | `qa-test-strategy` | Knowledge | Jira, Zephyr | Test Case Gen, Automation, Release |
| 5 | Test Case Generation | `qa-test-case-generation` | Knowledge | Zephyr, Jira | Automation, Execution, Release |
| 6 | Automation Engineer | `qa-automation-engineer` | Knowledge | Maestro, Playwright, GitHub, Zephyr | Execution, Release |
| 7 | Execution Analysis | `qa-execution-analysis` | Knowledge | Maestro, Playwright, GitHub, Zephyr, Jira | Proxy/Crash (RCA), Bug, Release |
| 8 | Proxy Analysis | `qa-proxy-analysis` | Proxy, Knowledge | GitHub, Jira, Playwright, Maestro | Bug, Crash, Release |
| 9 | Crash Analysis | `qa-crash-analysis` | Crashlytics, Knowledge | GitHub, Jira, Maestro | Proxy, Bug, Release |
| 10 | Bug Reporting | `qa-bug-reporting` | Knowledge | Jira, GitHub, Zephyr | Release, Automation (regression), KB |
| 11 | Release Quality | `qa-release-quality` | Knowledge | Jira, Zephyr, GitHub, Crashlytics | Human release owner, KB |

## Orchestration (the agents collaborate in sequence)
```
Requirement Analysis ─▶ Git Impact ─▶ Design Review ─▶ Test Strategy ─▶ Test Case Generation
        └─▶ Automation Engineer ─▶ (CLI/CI run, no AI) ─▶ Execution Analysis
                    ├─▶ Proxy Analysis ┐
                    └─▶ Crash Analysis ┘─▶ Root-Cause Analysis ─▶ Bug Reporting ─▶ Release Quality ─▶ human decision
```
Each agent reads/writes **artifacts** (see each Skill's *Produced Artifacts*), so runs are auditable,
resumable, and orchestratable. Confirmed defects feed the Knowledge Base and become regression coverage —
closing the loop.

## Uniform contract (every Skill)
Purpose · When to use / When NOT to use · Hand-offs · Inputs · Dependencies · MCP execution rules · Workflow
· Reasoning steps · Output contract (the shared Standard Output Contract) · Produced Artifacts · Confidence
reporting · Guardrails · Failure conditions · Extension points · Quality Checklist · Versioning & Change Notes.

## Adding a new agent (plugin) — no core change
New capability = a new `.claude/skills/qa-<name>/SKILL.md` stamped from `skills/_SKILL_TEMPLATE.md` + a
prompt (`prompts/`) + optional module (`source_code/plugins/`) + optional template (`templates/`) + a
workflow hook. Planned plugins: Visual Testing · Accessibility · Security · Performance · API-Contract ·
Test-Data · Regression-Optimization · Self-Healing · Release-Prediction · Root-Cause-Prediction. Add its row
to the table above and it participates in orchestration.

## Governance
Every Skill inherits `CLAUDE.md`: evidence classes (Observed/Evidence/Recommendation/Assumption/Unknown),
confidence reporting, KB-first retrieval, human-approval gates for outward/destructive actions, never
fabricate, never approve releases. Client-neutral by construction.
