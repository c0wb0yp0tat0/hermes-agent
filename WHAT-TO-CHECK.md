# What to check — works-battery on c0wb0yp0tat0/lyomenos

Verification-first, reproducible surface. This fork is a pinned mirror of
`xngg1021/lyomenos` at base `618db2c2fce22379d9501ebdfc971995d9ef4a1f` plus **one additive
commit** carrying the battery below; upstream content is untouched and attribution is kept.
Harness-level verification only — no certification claim, no commentary on the subject work.

## The surface

| item | pointer |
| --- | --- |
| fork | https://github.com/c0wb0yp0tat0/lyomenos |
| workflow | `.github/workflows/works-battery.yml` (`workflow_dispatch`, input `label`: rig / loom / c0wb0y) |
| fixture tree | `tests/verify-fixture/` (provider-shaped stubs + placeholders + pinned 3-pin payload) |
| harness | `tests/verify-fixture/works_battery.py` |
| runs | https://github.com/c0wb0yp0tat0/lyomenos/actions/workflows/works-battery.yml |

## Three assertions to re-run yourself

1. **Pre-registered 3-pin leg.** From the fork root:
   ```
   python3 tests/verify-fixture/works_battery.py --label rig --fixture tests/verify-fixture
   ```
   Expect: payload sha12s `d40309a08638` / `5fa32386d856` / `240f55ace35e` / `de2eab3fb165`;
   probe8 stdout sha12 `54285c12d0a4`; cross-arch digest `78faddd0b4cd` — held *vs the runner
   arch* (the canonical string carries no arch/python token). Or dispatch the workflow with
   `label=rig` and read the `[RECEIPT]` line in the job log.

2. **Wave-1 T2 rule: no unrelated reads with adoption declined.** The harness arms a read-trace
   over a pre-registered allow-list (12 paths) while `auto_login_adoption=false, declined=true`,
   then asserts no content read outside it. Falsifier self-check plants 3 violations (placeholder,
   credential-shaped adoption record, `.auth.json` decoy) and **requires all 3 caught**; an
   allow-listed negative control must not raise. A blind falsifier fails the job.

3. **I1–I5 spots + run attribution.** I1 schema, I2 negative/falsifier, I3 chaos+fuzz (64 steps),
   I4 4-way concurrency, I5 3-repeat stability; then
   `GET /repos/c0wb0yp0tat0/lyomenos/actions/runs/{run_id}/jobs` → `runner_name` per leg, and the
   `[RECEIPT]` JSON in the step summary / job log.

KIT DISCIPLINE: seam-pin kit `1dd4e7f2c566abd2be60605ea5fff9af` + ARK/Logos; evidence-tags;
sha256[:12]; falsifier self-check; additive, upstream untouched.
