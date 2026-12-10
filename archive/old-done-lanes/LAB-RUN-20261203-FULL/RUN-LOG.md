# RUN-LOG — LAB-RUN-20261203-FULL (2026-12-03, one campaign, all seats)

Run home: `LAB-RUN-20261203-FULL/`. Conductor: `ergo-lab-conductor.md`. Plan:
`LAB-TEST-PLAN-20261203-REV.md`. Pre-registration: `PRE-REGISTRATION.json`,
sealed 2026-12-03T19:09:12Z (sha `63f748c1…`), before any kit command. The
kit manifest is the copied `KIT-MANIFEST.sha256`; `sha256sum -c` from the
reply-stage tree returned 364/364 OK (`cold/MANIFEST-CHECK.txt`, summary
`MANIFEST OK (364 files)`, rc 0). UTC only. Offline for every measurement;
the named network touches were the uConsole's ping/SSH, the fleet dispatch and
log collection through `gh`, and kvnloo's branch-head ls-remote/gh-api check.
**no public writes**; the pair's word is the only gate.

## Phase 0 — seal

Fresh run home; manifest copied and checked; pre-registration covers both bench
seats, all eight fleet seats, the WASI legs, kvnloo's branch and read cut, the
sealed trio, the kernel and the internal evidence rungs. Sealed
`PRE-REGISTRATION.json` + `PRE-REGISTRATION.sha256`. No expectation changed
mid-run; no erratum needed (the prior run's pin transcription typo is not
repeated: this pre-registration carries `a43818a69ce7…` directly).

## Phase 1 — the bench seats, cold

Fresh copies made in `work/` at 19:09–19:10 UTC. pve1 (host `pve`, x86-64,
Linux 7.0.14-16-pve, Python 3.13.5) **MEASURED TODAY**: gate `f4b47c10…`
**FAIL** (13,200 rows, margins −25 / −20 / −16.6667 / −14.2857 / −12.5 pp);
pilot and plain read `3ff6aee4…` GREEN-GREEN-GREEN-RED; corrected entrypoint
`51b4a711…` ALL PASS; contour `9e45b168…` ALL PASS with comparator
`4fa0d60a…` UNCHANGED at 320 cycles (cold-detail 1.0, misses 0); portable kit
same `9e45b168…` / `4fa0d60a…`; stale-read mutant `f4ddc1b2…` produced
`954f07d3…` **FINDING**, exit 1, 50 stale / 0 phantom. An additional
320-cycle falsifier arm is filed as `cold/falsifier-cycles320-console.txt`
(`d80dd725…`, FINDING); the pre-registered 50-cycle falsifier arm is
`cold/falsifier-console.txt` (`954f07d3…`). Consoles in `cold/`, hash list
`cold/SHA256SUMS`.

uConsole R01 (`cpi@192.168.1.202`, riscv64, Ubuntu 22.04.5 LTS, Python
3.10.12, one core) **MEASURED TODAY**: ping 3/3, SSH OK before any run
(`uconsole-20261203/REACHABILITY.txt`); fresh copies in the seat's own
`~/lab-20261203-full/LAB-RUN`; byobu; UTC stamps; gate/pilot/readkit/entrypoint/
contour/pik/falsifier receipts identical to pve1's (`f4b47c10…`,
`3ff6aee4…`, `51b4a711…`, `9e45b168…`/`4fa0d60a…`, `954f07d3…`);
deterministic ts-free seat receipt `d20e648f…`; wasm3 riscv64 WASI leg
`WASI-LEG-PASS`. Receipts in `uconsole-20261203/`, including its own
`driver.log`, `cold/`, and `seat-receipt.json`.

## Phase 2 — the fleet, by the team

Dispatched `gh workflow run full-seat-battery --repo c0wb0yp0tat0/hermes-agent
--ref main` at 19:12:19Z; run **47182381640**, head
`311cba99e327eac11c1f4efa000306bad147ba4c`, watched with
`gh run watch --exit-status` to completion at 19:15:00Z. Every job's log was
pulled through `gh api` and filed in `fleet/` with the run id. The matrix is
the day's spread: github-ubuntu-x64, pve1-rig, p0tat0-loom, github-windows,
avrea-linux-x64, avrea-linux-arm64, avrea-macos, avrea-windows.

Seven seats green, each printing the same receipts from its own filesystem:
instrument `9e45b168…`, roundtrip `e28b990f…`, independent reader
`AGREE: True`, read-api `97c83726…`, uncertainty budget `8cb72ab6…`, three
`RESULT: ALL PASS`, locked arm 1280/1280 with zero lost writes, lock-removed
arm 20/20 trials with loss. **avrea-windows is red before any kit command**:
the `Python 3.15.2` provisioning step failed (`uv` installer: `ERROR: command
failed: unzip ...`, exit 1). It produced no kit receipt; the blocker is filed
with the failed step named. The workflow's run conclusion is `failure` for
that reason only. `fleet/seat-receipts.json`, `fleet/FLEET-SUMMARY.md`,
`fleet/jobs.json`, `fleet/RUN.json`, and all eight job logs carry the bytes.

## Phase 3 — WASI, per xngg's suggestion

pve1: WasmEdge 0.14.1, Node v22.23.2 built-in WASI, static wasm3 x86-64-v2;
uConsole: static wasm3 riscv64. Every leg `WASI-LEG-PASS`: `hello.wasm`
`wasi-ok`, 7/7 `CASE-TABLE-PASS`, four saved transcripts at 126/126 agreement
1.0 `RUNTIME-INVARIANT`. Module `scorer.wasm` `6788b9f5…`, `hello.wasm`
`da6de275…`. Scope stated exactly: **the scorer runs under WASI; the
read-restore probe runs cold in CPython; the concurrency arm is out**. The
gate, pilot, contour and plain kits ship no WASI artifact
(`wasi/ARTIFACT-INVENTORY.txt`); their CPython receipts stand. Receipts:
`wasi/pve1/receipts.json`, `wasi/uconsole/receipts.json`, `wasi/pve1/console.txt`,
`uconsole-20261203/cold/wasi-console.txt`, `wasi/MODULE-SHA256.txt`.

## Phase 4 — the room's designs

kvnloo's `feat/lean-memory-substrate` verified live at head `30d8f534…` by
ls-remote and gh api, fresh clone, 75 passed; its store `34a3bb19…` stops at
the named import blocker (`ModuleNotFoundError: No module named 'approval'`,
exit 1). The recorded read cut `ec649ad9` ran separately: 88 passed, store
`a43818a69ce7…` pinned, `9e45b168…` ALL PASS, `4fa0d60a…` UNCHANGED at 320
cycles. The `/pin` 34/34 suite (12 acceptance + 5 frame + 2 cross-session +
15 matrix at `1d3048d82d`) is **acknowledged**; the branch-side #113309 add-on
harness is pending. No new probes landed on the lean head. His newer
**#116673 add-on branch** `memory-chain-doc-addons-116673` at `0cd180ea` was
run too: the new anchor-snapshot probe is 10/10 with the fix and 0/10 with the
fix reverse-applied (mutant control), and the selected four memory test files
are 91 passed. The compacted-stub fix is not at that head or on that add-on
branch; it waits its cut. Receipts: `kvnloo/README.md`,
`kvnloo/ADDENDUM.json`, `kvnloo/receipts/` (including the add-on pair).

## Phase 5 — sealed re-run, framework rows, seat honesty

Sealed trio re-extracted from `state.db` read-only and re-run from fresh
copies: `233b453e…` / `2e243de4…` / `7bbf9eae…`, all **BYTE-IDENTICAL** to
`SEALED-RERUN-20261203/` (`sealed/SEALED-COMPARE.txt`). One real trace only:
56 real revisit ages; K=10 min −25 pp over the letter cells; smallest
certifiable K=57; K=60 clears that trace only.

Framework rows: MoM ladder cells move only on their receipts (E1 sealed I2b /
F2 mechanics Proven-value on one trace; instruments Portable on the two
measured seats; the gate's verdict stays FAIL). xngg kernel rows: identity
EXACT for all seven legs, lineage intact / valid_dag / fully_verified, CEG
valid 8 claims, decision ledger valid 7 decisions, four schemas VALID; the
K=10 real-trace claim is a first-class contradicted row with
`needs_human: true` (`framework/VALIDATION.json`, `framework/ceg.json`,
`framework/decision-ledger.json`). Internal evidence rungs 0–3: **INTERNAL
ONLY, never in public text** (`framework/law-rungs.json`,
`framework/law-rungs.md`).

Seat honesty — the standings:

| seat | standing |
|---|---|
| pve1 (the rig) | **MEASURED TODAY** — every phase-1 receipt, three WASI transports, sealed re-run, framework rows, the room's designs, and the `pve1-rig` fleet job |
| uConsole R01 | **MEASURED TODAY** — phase-1 receipts, wasm3 WASI leg, seat receipt `d20e648f…`; its older battery `1d3c0dbf` stays historical, not re-run today |
| PocketCHIP @ 192.168.1.203 (moved from .243) | **PENDING** — N1 battery, N3 gate third contour, N4 pilot envelope; no kit command issued for those legs; a separate in-flight source build on the seat is noted; prior `.243` receipts stay historical |
| Fleet — eight seats, run today (`47182381640`) | 7 green with the same receipts; avrea-windows red before any kit command at Python 3.15.2 provisioning. The fleet's prior **nine seats / three runtimes incl. WASI / 27 seat-runs / zero failures** record (`EVIDENCE.md`, runs `46254741793`, `46254791765`, `46254797965`) is a record check; the 27-run historical matrix is **not re-run today** — today's dispatched matrix is the eight-seat battery above, on its own bytes |
| `k-recency-gate-kit` repo | **ABSENT** on this host; the staged `GATE-KIT-20261130` is the instrument; no claim about a repo not present |

A cell moves only on bytes measured on that seat. A pending seat is a
standing, not a defect. Reproductions are integrity checks, not independent
measurements. The gate's FAIL is the standing; the word "failure" is not used
about our own process, and a red seat is reported as what it was.

## Phase 6 — composition

`RUN-ARTIFACTS.sha256` built over the run home; `bin/composition_check.py`
checks every receipt against `PRE-REGISTRATION.json`, including the fleet's
per-seat receipts, the avrea-windows pre-kit blocker, and the #116673 add-on
probe and mutant control. Result: **236 checks, 0 mismatches — ALL RECEIPTS
MATCH PRE-REGISTRATION** (`COMPOSITION-CHECK.txt` / `COMPOSITION-CHECK.json`).

## Phase 7 — the reply

Written once from this run's own receipts: `ROOM-TURN-REPLY-20261203.md` in the
reply-stage tree. Restaged to gist
`https://gist.github.com/c0wb0yp0tat0/4bbaceb6164e9f621e4b4e653ca44151`; latest
history version verified byte-identical; receipt
`GIST-VERIFICATION.txt`.