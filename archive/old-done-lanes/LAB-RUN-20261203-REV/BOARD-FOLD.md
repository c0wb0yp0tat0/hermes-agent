## LAB RUN FOLD 2026-12-03 (REV) — one bench day, two seats, three WASI transports, the room's designs cold

Run home: `LAB-RUN-20261203-REV/`. Plan: `LAB-TEST-PLAN-20261203-REV.md`. Pre-registration
sealed 17:42:10Z before any run (manifest 364/364 OK); one transcription typo in the
pre-registered pin store hash is corrected in `PRE-REGISTRATION-ERRATUM.md`, not silently
edited. Composition: **171 checks, 0 mismatches — ALL RECEIPTS MATCH PRE-REGISTRATION**
(the store row is checked against the erratum and the kit gate). UTC 17:42:10Z–17:58:20Z.

### Phase 1 — cold from fresh copies, both seats measured today

pve1 and the uConsole R01 (`cpi@192.168.1.202`, ping 3/3, SSH OK, `~/h-rig` pin, byobu,
UTC stamps) ran the same legs. One bench day, no first/second sequencing.

| leg | pve1 | uConsole R01 |
|---|---|---|
| gate kit | `f4b47c10…` **FAIL**, 13,200 rows; min −25 / −20 / −16.6667 / −14.2857 / −12.5 pp | same `f4b47c10…` **FAIL**, 246 s |
| stale-read falsifier | `954f07d3…` **FINDING**, exit 1, 50 stale / 0 phantom, mutant `f4ddc1b2…` | same `954f07d3…` **FINDING**, exit 1, 50 / 0 |
| phase-1 pilot | `3ff6aee4…` GREEN-GREEN-GREEN-RED | same `3ff6aee4…` |
| plain read kit, separate filing | `3ff6aee4…` | same `3ff6aee4…` |
| corrected 6609dac entrypoint | `51b4a711…` ALL PASS; store `a43818a69ce7…` | same `51b4a711…` |
| read-restore contour, 320 cycles | `9e45b168…` ALL PASS, cold-detail 1.0, misses 0; comparator `4fa0d60a…` UNCHANGED | same |
| portable-instrument-kit cross-check | `9e45b168…` / `4fa0d60a…` | same |
| seat receipt | host/kernel/UTC in side file | deterministic ts-free `d20e648f…` |

### Phase 1W — the WASI verification path the room suggested

Module bytes, not a label: `scorer.wasm` `6788b9f5…`, `hello.wasm` `da6de275…`.

- **pve1:** WasmEdge 0.14.1 (`11a3cb80…`), Node v22.23.2 built-in WASI (`wasirun-node`
  `fcc1d44a…`), static wasm3 x86-64-v2 (`b366f9c0…`). Each: `wasi-ok` positive control,
  7/7 case table, and all four 126-row transcript cross-checks at 126/126 agreement 1.0
  (`RESULT: RUNTIME-INVARIANT`). All `WASI-LEG-PASS`.
- **uConsole:** static wasm3 riscv64 (`cb66b88e…`). Same `wasi-ok`, 7/7, four 126/126,
  `WASI-LEG-PASS`. WasmEdge has no riscv64 build; Node is absent on the seat.
- **Absent where absent:** `GATE-KIT-20261130`, `PILOT-KIT-PHASE1`,
  `READ-RESTORE-CONTOUR-20261130`, and the plain read kit ship no `.wasm` and no WASI
  runner; they were not run "under WASI". The WASI module in the two-way-door kit is the
  enforcement scorer; the read-restore probe itself is pure-stdlib Python and ran cold.
- The linkage is the shape we adopted, stated once: DP1–DP3 import nothing from the runtime
  above them and pass plain dicts/strings, so the same production bytes run cold and under a
  WASI transport where a module ships. WASI's ceiling is stated: no file locking, no
  subprocess, so the read path and classifier run there, never the concurrency arm.

Receipts: `wasi/ARTIFACT-INVENTORY.txt`, `wasi/MODULE-SHA256.txt`,
`wasi/pve1/receipts.json`, `wasi/uconsole/receipts.json`, and the raw per-runtime outputs.

### Phase 1K — kvnloo's lean-memory-substrate branch cold (the room's design, tested)

- Branch head verified by `git ls-remote` and `gh api`: `30d8f534f1f02eed9fb116fcb11ae7b9cc9165d8`.
  Fresh clone, no `studies/`. The named read commits `fe5a5264`/`ec649ad9` exist in the fork
  but are **not ancestors of this head** (merge base `681346296c…`).
- Branch head as found: **75 tests passed** (4.75 s: memory tool, schema, compaction recovery
  pointers). Its `tools/memory_tool_store.py` is `34a3bb19…`; the read-restore kit ran against
  it and stopped at import (`ModuleNotFoundError: approval`, exit 1) — the receipt of what
  ran, not a pass and not a verdict on the design.
- The recorded read cut was checked out separately at `ec649ad9`: **88 tests passed** (4.11 s).
  Its store bytes are the pin (`a43818a69ce7…`), and the cold read-restore kit returned
  `9e45b168…` **ALL PASS** + `4fa0d60a…` **UNCHANGED** at 320 cycles, exit 0.
- The two compaction-time fixes named in kvnloo's proposal are **not present at this head**
  (no `chain_docs`/`orphan_docs`, no compacted `memory(action='read', doc=…)` stub test); his
  probes will be run the moment they land. The `/pin` #113309 acceptance has **no runnable
  harness** on the branch or in the kits: pre-registered, waits its harness. The uConsole did
  not run the repo suite (pytest absent, no uv, no system-wide install); its own phase-1 and
  WASI legs are measured.
- Receipts: `kvnloo/README.md`, `kvnloo/ADDENDUM.json`, `kvnloo/receipts/`.

### Phase 2 — sealed real trace re-run (pve1)

`mining-report.json` `233b453e…`, `band-report.json` `2e243de4…`, `refine-report.json`
`7bbf9eae…`: all three **BYTE-IDENTICAL** to `SEALED-RERUN-20261203`. The one real trace
stays at its actual size (one session, 56 revisit ages); K=10 fails the letter there, the
smallest certifiable K is 57, K=60 clears that trace. Integrity reproduction, not
independent evidence and not a field claim.

### Phase 3 — framework rows

- **MoM ladder:** gate instrument **Portable** on two seats with verdict **FAIL** standing;
  pilot/plain/entrypoint/contour/portable **Portable**; WASI scorer transport **Portable**
  on pve1 (three transports) and the uConsole (wasm3) with the read-path ceiling stated;
  E1 sealed I2b / F2 mechanics **Proven-value**, scoped to one trace; fleet **Proven-value on
  its own record**, not re-run today. Chip N1/N3/N4 current seat **PENDING**; N5/N8 battery
  prior only.
- **xngg kernel:** identity **EXACT** for all seven legs; lineage intact / valid_dag /
  fully_verified; CEG **valid** (8 claims) with the K=10 real-trace claim kept as a
  first-class contradicted row, `needs_human: true`; decision ledger **valid** (7 decisions);
  all four schemas validate. `framework/VALIDATION.json`.
- **Internal evidence rows (never public):** the nine sections land **3, 2, 3, 2, 3, 2, 3, 2, 2**,
  zero discrepancies. WASI transport legs 3 on both seats; N5/N8 uConsole phase-1 + WASI 3
  today (battery prior only); chip current seat UNASSESSED; fleet on its own record; Reply
  batch 2; Child RFC 1.

### Phase 4 — seat honesty

| seat | standing |
|---|---|
| pve1 | **MEASURED today** — every phase-1 receipt, three WASI transports, sealed re-run, framework rows |
| uConsole R01 | **MEASURED today** — phase-1 receipts + wasm3 WASI legs; battery prior only |
| PocketCHIP @ 192.168.1.203 (moved from .243) | **PENDING** N1/N3/N4; no command issued; `.243` receipts historical |
| fleet (nine seats) | **DOCUMENTED, NOT RE-RUN TODAY** — WasmEdge/wasm3/Node WASI, 27 seat-runs, zero failures, runs `46254741793`/`46254791765`/`46254797965`, `EVIDENCE.md` |
| k-recency-gate-kit repo | **ABSENT** on this host; staged `GATE-KIT-20261130` used |

Reproductions are integrity checks, not independent measurements. A cell moves only on bytes
measured on that seat. A pending seat is a standing, not a defect.