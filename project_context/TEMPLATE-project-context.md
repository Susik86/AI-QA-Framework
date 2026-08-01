# Project Context — <CLIENT/PROJECT NAME>

> Copy to `clients/<name>/project_context/project-context.md` and complete. **Required** fields must be
> filled or explicitly marked `UNKNOWN — <reason>` (the framework surfaces Unknowns; it never fabricates).
> Optional fields improve reasoning. Secrets: **references only**, never values.
> Field legend: **[R]** required · **[O]** optional.

## 1. Project information  [R]
- **Name:** <client/product name>
- **Description:** <what the product does, in 2–3 lines>
- **Customer-facing brand / internal name:** <if they differ>
- **Teams & contacts:** <product owner, dev lead, QA lead — roles, not necessarily names>
- **Key links:** <dashboards, wiki, design system, status page>  [O]

## 2. Technology stack  [R]
- See `technology-stack.md` (from `TEMPLATE-technology-stack.md`). Summarize platforms here:
  <web / iOS / Android / API / desktop; frameworks>

## 3. Jira (requirements & defects system of record)  [R]
- **Base URL:** <https://<org>.atlassian.net>
- **Project key(s):** <ABC, DEF>
- **Issue types used:** <Story, Bug, Epic, Task>
- **Key fields/conventions:** <acceptance-criteria field, severity/priority fields, components, labels>
- **Traceability convention:** <how requirements ↔ cases ↔ defects are linked>  [O]

## 4. GitHub (code & change system of record)  [R]
- **Repository(ies):** <org/repo, org/repo>
- **Default branch:** <main>
- **PR conventions:** <naming, required checks, review policy>
- **Module/ownership map:** <path → feature/team, if available>  [O]

## 5. Figma (design source)  [R if UI product]
- **File/project links:** <urls for the surfaces under test>
- **Design system / component library:** <link>  [O]
- **State/flow conventions:** <how designers denote empty/error/loading states>  [O]

## 6. API documentation  [R if API product]
- **Base URLs per environment:** <dev/staging/prod>
- **Contract/OpenAPI location:** <url or repo path>
- **Auth model:** <OAuth/JWT/API-key; how tokens are obtained — reference, not secret>
- **Rate limits / notable constraints:** <...>  [O]

## 7. Business rules  [R]
- **Domain rules:** <the rules QA must honor — generic to this client, no framework logic>
- **Roles & permissions model:** <roles, and per-role access; how "No Access/View/Edit" behaves>  [R]
- **Critical flows:** <the highest-impact user journeys — drive risk-based testing>  [R]
- **Compliance/regulatory needs:** <if any: privacy, accessibility level, industry rules>  [O]

## 8. Environment information  [R]
- **Environments/tenants:** <dev/staging/prod; multi-tenant? subdomain scheme?>
- **URLs per environment:** <...>
- **Device/browser targets:** <device serials + OS; browsers + versions>
- **Test data:** <how test data is provisioned; datasets/markers convention>
- **Credentials:** <REFERENCE ONLY — secrets manager keys / env var names; test accounts + roles by reference>
- **Authorized testing scope:** <what security/performance probing is permitted, and where>  [R]

## 9. Known constraints & risks  [O]
- <e.g. iOS local automation limitations; a subsystem pending; a flaky area; a debug-build dependency>

## 10. Release information  [O]
- **Cadence:** <weekly/biweekly/…>
- **Release gates/thresholds:** <crash-free target, severity gates — overrides go in config/>
- **Release history pointer:** <link or `clients/<name>/knowledge/release-history`>

---
### Completeness note
List any field left as `UNKNOWN` and its impact on QA coverage. These flow into every agent's Confidence
Report as Unknowns/blockers — they are visible, never silently assumed.
