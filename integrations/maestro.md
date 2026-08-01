# Adapter: Maestro

- **Capability:** `mobile-automation` (author + execute mobile flows: smoke/regression)
- **Vendor(s):** Maestro (swappable: Appium for gray-box/complex; same capability, different driver)
- **Used by:** Automation Engineer (author + validate), Execution Analysis (read results); CI executes with no AI

## Operations
| op | kind | governed | inputs → returns |
|----|------|----------|------------------|
| `mobile-automation.listDevices` | read | no | → connected devices/emulators |
| `mobile-automation.inspect` | read | no | device → UI hierarchy/selectors (authoring) |
| `mobile-automation.validateFlow` | read* | no | flow + device → observed run result + evidence (authoring validation) |
| `mobile-automation.runSuite` | execute | no** | tag/feature + device → results (invoked by CI, **no AI in loop**) |
| `mobile-automation.capture` | read | no | device → screenshot/log evidence |

\*validation *executes* a flow to confirm it passes; if the flow performs a **write-flow in a live tenant**
(submit/post/approve), that underlying action is **governed** (human-approved). \*\*suite runs are a
deterministic CI/CLI step; the adapter never puts AI in the execution loop.

## Client config
`app_id`/bundle + platform · device serial/UDID · env/base state · credentials **ref** · flow/suite location.

## Health check
`listDevices` returns the target device (`device`, not `unauthorized`/`offline`).

## Degradation (unavailable)
No device/tool → author flows **unvalidated**, marked **needs-validation**; **never report a green run not
observed**. Provide the CLI/CI command as the deliverable regardless.

## Platform note
Prefer Maestro on **Flutter release/AOT builds** (tolerant a11y polling); for gray-box use an Appium
`flutter-integration` adapter on a debug/profile build (see `knowledge/platform/flutter`).

## Vendor swap
Appium implements the same capability for gray-box/device-farm needs; suite layout/tags/runner contract is identical.
