# Project Context — Notely (example-project)

> FICTIONAL example. Secrets are references only. [R] required · [O] optional.

## 1. Project information  [R]
- **Name:** Notely
- **Description:** A cross-platform notes & tasks app. Users create notes and task lists inside shared
  **workspaces**, collaborate in real time, and sync across web and mobile.
- **Customer-facing brand / internal name:** Notely (internal codename "notebook")
- **Teams & contacts:** Product Owner (Notes squad) · Mobile Lead · Web Lead · Backend Lead · QA Lead
- **Key links:** design system <link> · status page <link> · analytics dashboard <link>  [O]

## 2. Technology stack  [R]
- Web · iOS · Android · REST API. Details in `technology-stack.md`.

## 3. Jira  [R]
- **Base URL:** https://notely.atlassian.net
- **Project key(s):** NOTE (product), NQA (QA)
- **Issue types:** Story, Bug, Epic, Task
- **Conventions:** acceptance criteria in the "Acceptance Criteria" field · severity via "Severity" field ·
  components = {Notes, Tasks, Sync, Sharing, Auth, Billing-free-tier} · label `qa-found` for QA-raised bugs.

## 4. GitHub  [R]
- **Repositories:** notely/app-mobile (Flutter) · notely/app-web (React) · notely/api (Node)
- **Default branch:** main · **PR conventions:** squash-merge, 1 review + green CI required.
- **Module/ownership map:** see `knowledge/architecture/mod-overview.md`.  [O]

## 5. Figma  [R]
- **File links:** Notely Web <link> · Notely Mobile <link> · Design System "Ink" <link>
- **State conventions:** designers annotate `empty / loading / error / success` per screen.  [O]

## 6. API documentation  [R]
- **Base URLs:** dev https://api.dev.notely.example · staging https://api.staging.notely.example · prod https://api.notely.example
- **Contract:** OpenAPI at notely/api `/openapi.yaml`
- **Auth model:** OAuth2 (PKCE) → JWT access/refresh; workspace-scoped tokens. Token retrieval: reference
  `NOTELY_TEST_OAUTH` in the secrets manager (not stored here).
- **Notable constraints:** free-tier workspaces capped at 3 collaborators; rate limit 60 req/min/user.  [O]

## 7. Business rules  [R]
- **Domain rules:** a note/task belongs to exactly one workspace · deleting a workspace soft-deletes its
  content (30-day restore) · offline edits sync on reconnect with last-write-wins + conflict flag.
- **Roles & permissions model  [R]:**
  | Role | Notes/Tasks | Sharing | Workspace settings | Billing |
  |------|-------------|---------|--------------------|---------|
  | Owner | Edit | Manage (invite/remove, set roles) | Edit | Manage |
  | Editor | Edit | Share (invite Viewers/Editors) | View | No Access |
  | Viewer | View | No Access | View | No Access |
  - "No Access" → the control is hidden **and** the API denies it (server-side).
- **Critical flows  [R]:** sign-in/SSO · create/edit note · create/complete task · **share a note/invite a
  collaborator** · **offline edit → sync** · workspace switch.
- **Compliance/regulatory:** none beyond standard privacy + WCAG AA target.  [O]

## 8. Environment information  [R]
- **Environments/tenants:** dev · staging · prod. Multi-tenant by **workspace** (not subdomain).
- **URLs:** web dev https://dev.notely.example · staging https://staging.notely.example · prod https://app.notely.example
- **Device/browser targets:** Android 12–15 (Pixel 6, Galaxy A-series) · iOS 16–18 (iPhone SE, 14, 15) ·
  Chrome/Firefox/Safari latest-2 · viewports 360 / 768 / 1280.
- **Test data:** seeded workspaces per role via the `notely-seed` fixture; markers convention `QA-<case>-<yyyymmdd>-<rand>`.
- **Credentials:** REFERENCE ONLY — `NOTELY_TEST_OWNER`, `NOTELY_TEST_EDITOR`, `NOTELY_TEST_VIEWER` (secrets manager).
- **Authorized testing scope  [R]:** functional + performance + security observation on **dev & staging
  only**; **no** load/security probing against prod; no destructive/DoS actions anywhere.

## 9. Known constraints & risks  [O]
- Flutter mobile ships **release/AOT** builds → native Appium selectors flaky; prefer Maestro (see
  technology-stack.md and `knowledge/platform/flutter`).
- Offline-sync conflict handling is the historically riskiest area (see `knowledge/known-issues`).

## 10. Release information  [O]
- **Cadence:** biweekly. **Gates:** crash-free ≥ 99.5%; no open Blocker/High; smoke + impact-regression green.
  (Overrides in `config/config.yaml`.) **History:** `knowledge/release-history/`.

### Completeness note
All [R] fields provided. Open Unknown: prod performance budgets not yet formally defined → perf assessment on
prod is out of scope this cycle (recorded in the readiness report).
