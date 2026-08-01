# knowledge/module-library/

**Purpose:** the project's module map — path → feature/module → owner, plus centrality (shared/foundational
vs leaf). The backbone of change-impact analysis. **Scope:** **client** (the map is project-specific).
**Retrieval tags:** module, ownership, centrality, dependency, <feature>. Used heavily by Git Impact and
Test Strategy.

## How this accrues
Seeded at onboarding from the repo/architecture (`std-module-map`, `std-centrality` in
`knowledge/architecture/`). Updated by ingestion when Git Impact discovers a new module or a high-blast-radius
dependency. Accurate module facts let a small diff in a shared module be correctly recognized as high-impact.
Starts minimal; grows as the codebase is mapped.
