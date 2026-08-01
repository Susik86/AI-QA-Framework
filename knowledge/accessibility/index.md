# knowledge/accessibility/

**Purpose:** reusable accessibility standards (WCAG-aligned, generic), used by Design Review, Test Case
Generation, and a future Accessibility plugin. `scope: framework`. **Retrieval tags:** a11y, wcag, contrast,
focus, screen-reader, semantics. **Status:** seeded.

## Seed standards
- **std-contrast** — text/meaningful-graphics meet WCAG AA contrast (4.5:1 normal, 3:1 large); verify in light + dark themes.
- **std-touch-target** — interactive targets meet minimum size (~44×44pt iOS / ~48×48dp Android) with adequate spacing.
- **std-labels-and-roles** — every control has an accessible name/role/state; images have alt text; icon-only buttons are labeled.
- **std-focus-order** — logical focus order; visible focus indicator; no keyboard/focus traps; all actions reachable without a pointer.
- **std-text-scaling** — layouts survive OS font scaling / dynamic type up to the platform max without truncation or overlap.
- **std-screen-reader** — content is meaningfully navigable and announced by the platform screen reader (TalkBack/VoiceOver); live regions announce dynamic changes.
- **std-no-color-only** — information is never conveyed by color alone (add icon/text/pattern).
