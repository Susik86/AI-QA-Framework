# knowledge/compatibility/

**Purpose:** reusable compatibility-testing standards across devices, OS versions, browsers, and form
factors. Used by Design Review, Test Strategy, Execution. `scope: framework`. **Retrieval tags:**
compatibility, responsive, devices, os-versions, browsers, breakpoints. **Status:** seeded.

## Seed standards
- **std-device-os-matrix** — test the client's declared min→max OS versions and representative device tiers (low/mid/high); don't assume the newest only.
- **std-responsive-breakpoints** — verify layout at each target breakpoint (mobile/tablet/desktop) and orientation changes.
- **std-browser-matrix** — cover the declared browser matrix (engine families: Chromium/Gecko/WebKit), not just one.
- **std-density-and-resolution** — verify across screen densities/resolutions; assets and tap targets scale correctly.
- **std-degraded-conditions** — behavior under low memory, slow/offline network, and reduced permissions is acceptable.
- **std-input-modalities** — touch, keyboard, mouse, and (where relevant) stylus/gamepad inputs all work.
