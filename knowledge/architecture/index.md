# knowledge/architecture/

**Purpose:** how system architecture is captured for QA reasoning. At **framework scope** this holds
*standards for documenting architecture*; the actual system architecture is **client memory**
(`clients/<name>/knowledge/architecture/`, `scope: client:<name>`) — seeded during onboarding
(`KNOWLEDGE-INITIALIZATION.md`). **Retrieval tags:** architecture, modules, dependencies, critical-paths,
data-flow. Used heavily by Git Impact and Test Strategy.

## Framework standards for capturing architecture
- **std-module-map** — record a path → feature/module → owner map so change-impact can translate diffs to
  affected features.
- **std-critical-paths** — document the highest-impact user journeys and their backing services (drives
  risk + smoke).
- **std-data-and-integrations** — capture data stores, external integrations, and trust boundaries (informs
  data-integrity and security testing).
- **std-centrality** — flag shared/foundational modules (auth, navigation, data layer, config) whose changes
  have outsized blast radius.

## Client content (added per project)
System overview · module map · critical paths · data flow · integration points · tech constraints. Entries
are `scope: client:<name>`; keep generic patterns here, specifics in the client folder.
