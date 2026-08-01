# Repository Tree — AI-QA-Framework v1.0.0

Generated snapshot of the finalized repository (excludes `.git`). Source of truth for the v1.0.0 release.

```
AI-QA-Framework/
├── .claude/
│   └── skills/
│       ├── qa-automation-engineer/
│       │   └── SKILL.md
│       ├── qa-bug-reporting/
│       │   └── SKILL.md
│       ├── qa-crash-analysis/
│       │   └── SKILL.md
│       ├── qa-design-review/
│       │   └── SKILL.md
│       ├── qa-execution-analysis/
│       │   └── SKILL.md
│       ├── qa-git-impact-analysis/
│       │   └── SKILL.md
│       ├── qa-orchestrator/
│       │   └── SKILL.md
│       ├── qa-project-bootstrap/
│       │   └── SKILL.md
│       ├── qa-proxy-analysis/
│       │   └── SKILL.md
│       ├── qa-release-quality/
│       │   └── SKILL.md
│       ├── qa-requirement-analysis/
│       │   └── SKILL.md
│       ├── qa-test-case-generation/
│       │   └── SKILL.md
│       └── qa-test-strategy/
│           └── SKILL.md
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   ├── config.yml
│   │   ├── feature_request.md
│   │   └── question.md
│   └── PULL_REQUEST_TEMPLATE.md
├── automation/
│   └── README.md
├── clients/
│   ├── _TEMPLATE/
│   │   ├── config/
│   │   ├── defects/
│   │   ├── knowledge/
│   │   ├── project_context/
│   │   ├── reports/
│   │   ├── test_cases/
│   │   └── README.md
│   ├── example-project/
│   │   ├── config/
│   │   │   ├── config.yaml
│   │   │   ├── mcp-status.md
│   │   │   └── pipelines.md
│   │   ├── defects/
│   │   │   └── README.md
│   │   ├── knowledge/
│   │   │   ├── architecture/
│   │   │   │   └── mod-overview.md
│   │   │   ├── known-issues/
│   │   │   │   └── ki-offline-sync-duplicate.md
│   │   │   └── release-history/
│   │   │       └── rel-2026-06.md
│   │   ├── project_context/
│   │   │   ├── project-context.md
│   │   │   └── technology-stack.md
│   │   ├── reports/
│   │   │   └── onboarding-validation.md
│   │   ├── test_cases/
│   │   │   └── README.md
│   │   └── README.md
│   └── README.md
├── config/
│   └── README.md
├── defects/
│   └── README.md
├── docs/
│   ├── diagrams/
│   │   ├── architecture.mmd
│   │   ├── architecture.svg
│   │   ├── integrations.mmd
│   │   ├── knowledge-flywheel.mmd
│   │   ├── knowledge-flywheel.svg
│   │   ├── workflow.mmd
│   │   └── workflow.svg
│   ├── ARCHITECTURE.md
│   ├── build_deck.py
│   ├── build_pdf.py
│   ├── EXECUTIVE_PRESENTATION.md
│   ├── EXECUTIVE_PRESENTATION.pdf
│   ├── EXECUTIVE_PRESENTATION.pptx
│   ├── EXTENDING.md
│   ├── GLOSSARY.md
│   ├── GOVERNANCE.md
│   ├── ONBOARDING.md
│   ├── PUNCHLIST-v1.1.md
│   ├── README.md
│   ├── REPOSITORY_TREE.md
│   ├── REVIEW-v1.md
│   └── WORKFLOW.md
├── integrations/
│   ├── adapter-contract.md
│   ├── crashlytics.md
│   ├── figma.md
│   ├── github.md
│   ├── jira.md
│   ├── knowledge-base.md
│   ├── maestro.md
│   ├── playwright.md
│   ├── proxy.md
│   ├── README.md
│   ├── routing-rules.md
│   └── zephyr.md
├── knowledge/
│   ├── accessibility/
│   │   └── index.md
│   ├── architecture/
│   │   └── index.md
│   ├── automation-standards/
│   │   └── index.md
│   ├── compatibility/
│   │   └── index.md
│   ├── decision-history/
│   │   └── index.md
│   ├── failure-patterns/
│   │   └── index.md
│   ├── known-issues/
│   │   └── index.md
│   ├── lessons-learned/
│   │   └── index.md
│   ├── localization/
│   │   └── index.md
│   ├── module-invariants/
│   │   └── index.md
│   ├── module-library/
│   │   └── index.md
│   ├── performance-patterns/
│   │   └── index.md
│   ├── platform/
│   │   ├── android/
│   │   │   └── index.md
│   │   ├── api/
│   │   │   └── index.md
│   │   ├── flutter/
│   │   │   └── index.md
│   │   ├── ios/
│   │   │   └── index.md
│   │   ├── web/
│   │   │   └── index.md
│   │   └── index.md
│   ├── previous-bugs/
│   │   └── index.md
│   ├── regression-lessons/
│   │   └── index.md
│   ├── security-patterns/
│   │   └── index.md
│   ├── testing-standards/
│   │   ├── index.md
│   │   └── std-risk-based-prioritization.md
│   ├── entry-schema.md
│   ├── ingestion-rules.md
│   ├── promotion-rules.md
│   ├── README.md
│   └── retrieval-rules.md
├── project_context/
│   ├── BOOTSTRAP-GUIDE.md
│   ├── KNOWLEDGE-INITIALIZATION.md
│   ├── MCP-CONNECTION-CHECKLIST.md
│   ├── ONBOARDING-PROMPT.md
│   ├── README.md
│   ├── REQUIRED-VS-OPTIONAL.md
│   ├── SETUP-CHECKLIST.md
│   ├── TEMPLATE-project-context.md
│   ├── TEMPLATE-technology-stack.md
│   └── VALIDATION-CHECKLIST.md
├── prompts/
│   └── README.md
├── reports/
│   └── README.md
├── requirements/
│   └── README.md
├── skills/
│   ├── _SKILL_TEMPLATE.md
│   └── README.md
├── source_code/
│   ├── adapters/
│   │   └── .gitkeep
│   ├── common/
│   │   └── .gitkeep
│   ├── engine/
│   │   └── .gitkeep
│   ├── plugins/
│   │   └── README.md
│   ├── rag/
│   │   └── .gitkeep
│   ├── runners/
│   │   └── .gitkeep
│   └── README.md
├── templates/
│   ├── automation-recommendation.md
│   ├── bug-report.md
│   ├── coverage-report.md
│   ├── design-review.md
│   ├── execution-report.md
│   ├── README.md
│   ├── regression-strategy.md
│   ├── release-readiness-report.md
│   ├── requirement-review.md
│   ├── risk-assessment.md
│   ├── root-cause-analysis.md
│   ├── test-strategy.md
│   └── zephyr-test-case.md
├── test_cases/
│   └── README.md
├── testing_strategy/
│   └── README.md
├── .gitattributes
├── .gitignore
├── CHANGELOG.md
├── CLAUDE.md
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
├── RELEASE_NOTES.md
├── ROADMAP.md
├── SECURITY.md
└── VERSION
```

## Inventory summary
- Tracked files: run `git ls-files | wc -l`  (v1.0.0 = 145)
- Skills: 13  ·  Templates: 12  ·  MCP adapters: 9  ·  Knowledge categories: 22

_Note: `source_code/*` subfolders are reserved (specification stage) and carry `.gitkeep`; the config/standards substrate is scheduled for v1.1 (see `docs/PUNCHLIST-v1.1.md`)._
