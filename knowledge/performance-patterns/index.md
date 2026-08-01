# knowledge/performance-patterns/

**Purpose:** reusable performance-testing patterns and signals, used by Proxy Analysis, Crash Analysis
(ANR/jank), Test Strategy, and a future Performance plugin. `scope: framework`. **Retrieval tags:**
performance, latency, throughput, memory, jank, budgets. **Status:** seeded.

## Seed patterns
- **pat-latency-budgets** — define per-operation latency budgets; flag calls exceeding them; measure p50/p95, not just averages.
- **pat-payload-and-chattiness** — flag oversized payloads and chatty/N+1 request patterns; they degrade perceived performance and battery.
- **pat-startup-and-ttid** — measure cold/warm start and time-to-interactive against targets.
- **pat-jank-and-anr** — dropped frames / main-thread blocking / ANRs are performance defects; correlate with the responsible operation.
- **pat-memory-leak** — watch retained memory growth across navigations; OOM risk on constrained devices.
- **pat-load-and-soak** — under expected concurrency and sustained load, verify no error-rate or latency cliff (authorized environments only).
