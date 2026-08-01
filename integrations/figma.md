# Adapter: Figma

- **Capability:** `design` (UI/UX review, design validation, missing states, accessibility review) — SoR for design
- **Vendor(s):** Figma (swappable: other design tools exposing files/frames/tokens; else AI-Vision plugin on exports)
- **Used by:** Design Review (primary), Requirement Analysis (states/flows), Test Case Generation (design conditions)

## Operations
| op | kind | governed | inputs → returns |
|----|------|----------|------------------|
| `design.getFile` | read | no | file id → pages/frames structure |
| `design.getFrame` | read | no | node id → frame details, variants, layers |
| `design.getScreenshot` | read | no | node id → rendered image (visual reference/comparison) |
| `design.getTokens` | read | no | file → variables/design tokens (contrast, spacing, type) |
| `design.getFlows` | read | no | prototype → flow/state transitions |
| `design.comment` | **write** | **yes** | node + body → comment |

## Client config
`file/project links` (surfaces under test) · `auth_ref` · design-system/library ref · state-annotation convention.

## Health check
`design.getFile` on a declared file → confirms access + auth.

## Degradation (unavailable)
Review from provided **exports/screenshots**; mark structural detail (tokens/variants/flows) **Unknown**. An
**AI-Vision** plugin can substitute image-based state/discrepancy analysis. Never fabricate frames, states,
tokens, or a11y attributes not observed.

## Governance & redaction
Comments are governed. Treat unreleased designs as confidential; store only QA-relevant facts in reports/KB.

## Vendor swap
Any design source exposing files/frames/tokens implements the same ops → Design Review unchanged.
