## LAB RUN FOLD 2026-12-03 (FULL) — one campaign: eight fleet seats (rig among them) + uConsole

Run home: `LAB-RUN-20261203-FULL/`. Pre-registration sealed 19:09:12Z
(`63f748c1…`), manifest 364/364 OK, no erratum. Composition: **236 checks, 0
mismatches — ALL RECEIPTS MATCH PRE-REGISTRATION**. Bench: pve1 and uConsole
cold from fresh copies. Fleet: `full-seat-battery` run `47182381640`, watched
to completion, every job log filed. No public writes.

### Phase 1 — the bench seats, cold

| leg | pve1 | uConsole R01 |
|---|---|---|
| gate kit | `f4b47c10…` **FAIL**, 13,200 rows; min −25 / −20 / −16.6667 / −14.2857 / −12.5 pp | same `f4b47c10…` **FAIL** |
| stale-read falsifier | `954f07d3…` **FINDING**, exit 1, 50 stale / 0 phantom, mutant `f4ddc1b2…`; extra 320-cycle arm `d80dd725…` | same `954f07d3…` **FINDING**, exit 1, 50 / 0 |
| phase-1 pilot | `3ff6aee4…` GREEN-GREEN-GREEN-RED | same |
| plain read kit | `3ff6aee4…` | same |
| corrected 6609dac entrypoint | `51b4a711…` ALL PASS; store `a43818a69ce7…` | same |
| read-restore contour, 320 cycles | `9e45b168…` ALL PASS, cold-detail 1.0, misses 0; comparator `4fa0d60a…` UNCHANGED | same |
| portable-instrument-kit cross-check | `9e45b168…` / `4fa0d60a…` | same |
| seat receipt | host/kernel/UTC side file | deterministic ts-free `d20e648f…` |

### Phase 2 — the fleet, by the team (run `47182381640`)

Seven of eight seats green, each printing its own `9e45b168…` instrument,
`e28b990f…` roundtrip, independent-reader AGREE True, `97c83726…` read-api,
`8cb72ab6…` uncertainty budget, three `RESULT: ALL PASS`, locked 1280/1280
zero lost writes, lock-removed 20/20 trials with loss:
github-ubuntu-x64 · pve1-rig · p0tat0-loom · github-windows · avrea-linux-x64
· avrea-linux-arm64 · avrea-macos. **avrea-windows** is red at the `Python
3.15.2` provisioning step (uv `unzip`, exit 1) before any kit command; no kit
receipt, blocker filed. All eight job logs and `fleet/seat-receipts.json` carry
the bytes.

### Phase 3 — WASI, the room's suggested verification path

`scorer.wasm` `6788b9f5…`, `hello.wasm` `da6de275…`. pve1: WasmEdge 0.14.1
(`11a3cb80…`), Node v22.23.2 built-in WASI (`wasirun-node` `fcc1d44a…`),
static wasm3 x86-64-v2 (`b366f9c0…`). uConsole: static wasm3 riscv64
(`cb66b88e…`). Every leg `WASI-LEG-PASS`: `wasi-ok`, 7/7 case table, four
126/126 cross-checks at agreement 1.0, `RUNTIME-INVARIANT`. Scope: scorer under
WASI; read-restore probe cold in CPython; concurrency arm out. Gate/pilot/
contour/plain ship no WASI artifact; their CPython receipts stand.

### Phase 4 — the room's designs

kvnloo `feat/lean-memory-substrate` head `30d8f534…` verified live, fresh clone,
**75 passed**; store `34a3bb19…` stops at `ModuleNotFoundError: 'approval'`,
exit 1. Read cut `ec649ad9` separately: **88 passed**, store `a43818a69ce7…`
pinned, `9e45b168…` ALL PASS, `4fa0d60a…` UNCHANGED at 320 cycles. `/pin`
34/34 acknowledged (12 acceptance + 5 frame + 2 cross-session + 15 matrix at
`1d3048d82d`); branch-side #113309 harness pending. No new probes on the lean
head. His newer #116673 add-on branch `memory-chain-doc-addons-116673` at
`0cd180ea` ran too: anchor-snapshot probe **10/10** with the fix, **0/10**
with the fix reverse-applied, selected four memory test files **91 passed**;
the compacted-stub fix waits its cut.

### Phase 5 — sealed re-run, framework rows, seat honesty

Sealed trio `233b453e…` / `2e243de4…` / `7bbf9eae…` all **BYTE-IDENTICAL**.
One real trace: 56 real revisit ages; K=10 min −25 pp; smallest certifiable
K=57; K=60 clears that trace only.

- **MoM ladder:** gate instrument **Portable** on two bench seats with verdict
  **FAIL** standing; pilot/plain/entrypoint/contour/portable **Portable**;
  WASI scorer transport **Portable** on four runtime legs with the read-path
  ceiling stated; E1 sealed I2b / F2 mechanics **Proven-value**, scoped to one
  trace; the seven green fleet seats move on their own job bytes; avrea-windows
  is a pre-kit red standing; chip N1/N3/N4 current seat **PENDING**.
- **xngg kernel:** identity **EXACT** for all seven legs; lineage intact /
  valid_dag / fully_verified; CEG **valid** (8 claims) with the K=10 real-trace
  claim as a first-class contradicted row, `needs_human: true`; decision ledger
  **valid** (7 decisions); all four schemas validate.
- **Internal evidence rows (never public):** nine sections **3, 2, 3, 2, 3, 2,
  3, 2, 2**, zero discrepancies; WASI legs 3 on both seats; N5/N8 uConsole
  phase-1 + WASI 3 today (battery prior only); chip UNASSESSED; fleet assessed
  from today's job logs; Reply batch 2; Child RFC 1.

| seat | standing |
|---|---|
| pve1 | **MEASURED today** — phase-1, three WASI transports, sealed re-run, framework rows, kvnloo, and the `pve1-rig` fleet job |
| uConsole R01 | **MEASURED today** — phase-1, wasm3 WASI, seat receipt `d20e648f…`; older battery prior only |
| PocketCHIP @ 192.168.1.203 | **PENDING** N1/N3/N4; no command for those legs; in-flight source build noted; `.243` historical |
| Fleet eight (run `47182381640`) | **7 green on today's bytes; avrea-windows red pre-kit** |
| Fleet prior nine-seat / 27-run record | **DOCUMENTED, NOT RE-RUN TODAY** — `EVIDENCE.md`, runs `46254741793`/`46254791765`/`46254797965` |
| k-recency-gate-kit repo | **ABSENT** on this host; staged `GATE-KIT-20261130` used |

A cell moves only on bytes measured on that seat. A pending seat is a standing,
not a defect. Reproductions are integrity checks, not independent measurements.