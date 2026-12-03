# SUMMARY — LAB-RUN-20261203-REV (MAP: asserted → status → basis)

**Verdict:** ALL RECEIPTS MATCH PRE-REGISTRATION — 171 checks, 0 mismatches
(`COMPOSITION-CHECK.json`). One transcription typo in the sealed pre-registration's pin
store hash is corrected in `PRE-REGISTRATION-ERRATUM.md`; the measured bytes match the
kit gate (`a43818a69ce7…`) and the original plan.

## Measured (this run's bytes)

| asserted | status | basis (path + hash) |
|---|---|---|
| gate FAILs on both seats at K=10 | **MEASURED** | `cold/gate-console.txt`, `uconsole-20261203/cold/gate-console.txt`; sweep `f4b47c106a75d534…`; 13,200 rows; min margins −25 / −20 / −16.6667 / −14.2857 / −12.5 pp |
| the instrument can fail | **MEASURED** | stale-read mutant `f4ddc1b2…`; `cold/falsifier-console.txt` + uConsole: `954f07d3…`, FINDING, exit 1, 50 stale / 0 phantom |
| pilot and plain read kits hold the envelope on both seats | **MEASURED** | `3ff6aee45b16d45b…`, GREEN-GREEN-GREEN-RED, both seats |
| corrected read entrypoint | **MEASURED** | `51b4a711cd7e30a35…`, ALL PASS, both seats |
| contour + portable read instruments | **MEASURED** | `9e45b168282a9b97…` ALL PASS, cold-detail 1.0, misses 0; comparator `4fa0d60ad81ef84e…` UNCHANGED, both seats at 320 cycles |
| WASI transport is the verification path | **MEASURED** | `wasi/pve1/receipts.json` (WasmEdge 0.14.1, Node v22.23.2, wasm3) and `wasi/uconsole/receipts.json` (wasm3 riscv64): module `6788b9f5…`/`da6de275…`; `wasi-ok`; 7/7 cases; four 126/126 agreement 1.0; all `WASI-LEG-PASS` |
| no WASI artifact in gate/pilot/contour/plain | **MEASURED** | `wasi/ARTIFACT-INVENTORY.txt`: NO WASI ARTIFACTS for each; CPython receipts filed instead |
| sealed real-trace re-run reproduces | **MEASURED** | `sealed/SEALED-COMPARE.txt`: three BYTE-IDENTICAL; `233b453e…` / `2e243de4…` / `7bbf9eae…` |
| kernel rows hold the contradiction | **MEASURED** | `framework/VALIDATION.json`: identity EXACT, lineage intact/valid_dag/fully_verified, CEG valid 8 claims with `needs_human: true`, ledger valid 7 decisions, four schemas VALID |
| internal evidence rows | **MEASURED (INTERNAL ONLY)** | `framework/law-rungs.json`: 3/2/3/2/3/2/3/2/2, zero discrepancies; WASI legs 3; uConsole phase-1 + WASI 3 today; chip UNASSESSED; fleet not assessed |
| kvnloo's branch runs cold | **MEASURED** | `kvnloo/receipts/branch-head-pytest.txt`: 75 passed at `30d8f534`; `branch-head-read-restore.txt`: store `34a3bb19…`, import blocker `approval`, exit 1 |
| kvnloo's recorded read cut is the pin | **MEASURED** | `kvnloo/receipts/read-cut-pytest.txt`: 88 passed at `ec649ad9`; `read-cut-read-restore.txt`: store `a43818a69ce7…` pinned, `9e45b168…` ALL PASS, `4fa0d60a…` UNCHANGED at 320 cycles |

## Not measured / not claimed

- **The gate's FAIL stands** on the fixed synthetic schedule and on the one real trace. K=10
  is not clearance. The smallest certifiable K on that trace is 57; K=60 clears that trace
  only. No generalization.
- **Fleet:** nine seats, three runtimes including WASI, 27 seat-runs, zero failures is
  `EVIDENCE.md`'s record, not this run's. We did not re-run the fleet today.
- **PocketCHIP** at `.203`: N1/N3/N4 pending; `.243` receipts historical.
- **kvnloo's two compaction-time fixes** are not at branch head `30d8f534`; his probes will
  run when they land. The **`/pin` #113309 harness** is not on the branch or in the kits:
  pre-registered, waits its harness. The uConsole repo suite was not run (pytest absent).
- **WASI ceiling:** no file locking or subprocess under WASI; the read path and classifier
  run there, never the concurrency arm. Gate/pilot/contour/plain ship no WASI artifact.
- **Reproductions** are integrity checks on our seats, not independent measurements and not
  a verdict on anyone else's work.

Run home: `LAB-RUN-20261203-REV/`. Plan: `LAB-TEST-PLAN-20261203-REV.md`. UTC
17:42:10Z–17:58:20Z. offline; no public writes.