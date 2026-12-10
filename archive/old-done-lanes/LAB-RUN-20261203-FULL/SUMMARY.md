# SUMMARY — LAB-RUN-20261203-FULL (MAP: asserted → status → basis)

**Verdict:** ALL RECEIPTS MATCH PRE-REGISTRATION — **236 checks, 0 mismatches**
(`COMPOSITION-CHECK.json`). One campaign: the kit's eight-seat fleet matrix
(the rig among them) plus the uConsole bench, all on bytes measured today.

## Measured (this run's bytes)

| asserted | status | basis (path + hash) |
|---|---|---|
| gate FAILs on both bench seats at K=10 | **MEASURED** | `cold/gate-console.txt`, `uconsole-20261203/cold/gate-console.txt`; sweep `f4b47c106a75d534…`; 13,200 rows; min margins −25 / −20 / −16.6667 / −14.2857 / −12.5 pp |
| the instrument can fail | **MEASURED** | stale-read mutant `f4ddc1b2…`; pre-registered 50-cycle arm `954f07d3…` FINDING exit 1, 50 stale / 0 phantom; extra 320-cycle arm `d80dd725…` also FINDING |
| pilot and plain read kits hold the envelope on both seats | **MEASURED** | `3ff6aee45b16d45b…`, GREEN-GREEN-GREEN-RED, both seats |
| corrected read entrypoint | **MEASURED** | `51b4a711cd7e30a35…`, ALL PASS, both seats |
| contour + portable read instruments | **MEASURED** | `9e45b168282a9b97…` ALL PASS, cold-detail 1.0, misses 0; comparator `4fa0d60ad81ef84e…` UNCHANGED, both seats at 320 cycles |
| fleet battery, same receipts on seven green seats | **MEASURED** | run `47182381640`, `fleet/seat-receipts.json`; instrument `9e45b168…`, roundtrip `e28b990f…`, read-api `97c83726…`, budget `8cb72ab6…`, AGREE True, three ALL PASS, locked 1280/1280 zero loss |
| avrea-windows red before any kit command | **MEASURED** | `fleet/144524917672-avrea-windows.log`; failed step `Python 3.15.2`; uv `unzip` error exit 1; no kit receipt |
| WASI transport is the verification path | **MEASURED** | `wasi/pve1/receipts.json` (WasmEdge 0.14.1, Node v22.23.2, wasm3) and `wasi/uconsole/receipts.json` (wasm3 riscv64): module `6788b9f5…`/`da6de275…`; `wasi-ok`; 7/7; four 126/126 agreement 1.0; all `WASI-LEG-PASS` |
| no WASI artifact in gate/pilot/contour/plain | **MEASURED** | `wasi/ARTIFACT-INVENTORY.txt`: NO WASI ARTIFACTS for each; CPython receipts filed instead |
| sealed real-trace re-run reproduces | **MEASURED** | `sealed/SEALED-COMPARE.txt`: three BYTE-IDENTICAL; `233b453e…` / `2e243de4…` / `7bbf9eae…` |
| kernel rows hold the contradiction | **MEASURED** | `framework/VALIDATION.json`: identity EXACT, lineage intact/valid_dag/fully_verified, CEG valid 8 claims with `needs_human: true`, ledger valid 7 decisions, four schemas VALID |
| internal evidence rows | **MEASURED (INTERNAL ONLY)** | `framework/law-rungs.json`: 3/2/3/2/3/2/3/2/2, zero discrepancies; WASI legs 3; uConsole phase-1 + WASI 3 today; chip UNASSESSED; fleet assessed from today's job logs |
| kvnloo's branch runs cold | **MEASURED** | `kvnloo/receipts/branch-head-pytest.txt`: 75 passed at `30d8f534`; `branch-head-read-restore.txt`: store `34a3bb19…`, import blocker `approval`, exit 1 |
| kvnloo's recorded read cut is the pin | **MEASURED** | `kvnloo/receipts/read-cut-pytest.txt`: 88 passed at `ec649ad9`; `read-cut-read-restore.txt`: store `a43818a69ce7…` pinned, `9e45b168…` ALL PASS, `4fa0d60a…` UNCHANGED at 320 cycles |
| kvnloo's newer #116673 add-on branch | **MEASURED** | `kvnloo/receipts/addons-116673-pytest.txt`: anchor-snapshot probe 10/10, selected four memory test files 91 passed at `0cd180ea`; `addons-116673-mutant-control.txt`: 0/10 with the fix reverse-applied |

## Not measured / not claimed

- **The gate's FAIL stands** on the fixed synthetic schedule and on the one real
  trace. K=10 is not clearance. The smallest certifiable K on that trace is 57;
  K=60 clears that trace only. No generalization.
- **Fleet:** seven of eight seats measured green today. The eighth
  (avrea-windows) is red at provisioning; its absence of kit bytes is filed, not
  smoothed. `EVIDENCE.md`'s nine seats / three runtimes / 27 seat-runs / zero
  failures is the prior record, not this run's.
- **PocketCHIP** at `.203`: N1/N3/N4 pending; `.243` receipts historical.
- **kvnloo's two compaction-time fixes** are not at lean head `30d8f534`. The
  anchor-snapshot fix landed on the separate #116673 add-on branch `0cd180ea`
  and is measured (10/10 with, 0/10 without); the compacted-stub fix waits its
  cut. The **`/pin` #113309 harness** is not on the branch or in the kits:
  34/34 acknowledged, add-on harness pending. The uConsole repo suite was not
  run (pytest absent).
- **WASI ceiling:** no file locking or subprocess under WASI; the read path and
  classifier run there, never the concurrency arm. Gate/pilot/contour/plain ship
  no WASI artifact.
- **Reproductions** are integrity checks on our seats, not independent
  measurements and not a verdict on anyone else's work.

Run home: `LAB-RUN-20261203-FULL/`. UTC 19:09:12Z–19:22Z. no public writes;
the gist is staging, gated by the pair's word.