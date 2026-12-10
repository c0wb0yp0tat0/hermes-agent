# LAB RUN 2026-12-03 REV

UTC_START 2026-12-03T17:42:10Z
UTC_END 2026-12-03T17:58:20Z
offline; no public writes

## Seats

pve1: MEASURED (today, fresh copies)
uConsole R01: MEASURED (today, reachability verified first: ping 3/3, SSH OK; ~/h-rig pin; byobu; UTC stamps)
PocketCHIP @ 192.168.1.203: PENDING — moved from .243; N1/N3/N4 not run; no command issued.
fleet: DOCUMENTED in EVIDENCE.md — nine seats, three runtimes incl. WASI, 27 seat-runs zero failures; not re-run today; runs 46254741793 / 46254791765 / 46254797965.
k-recency-gate-kit: ABSENT on this host; staged GATE-KIT-20261130 used.

## Phases

- Phase 0: manifest 364/364 OK; pre-registration sealed 17:42:10Z before any run. One
  transcription typo in the sealed store-hash expectation is corrected in
  PRE-REGISTRATION-ERRATUM.md (the measured bytes match the kit gate and the original plan).
- Phase 1: pve1 + uConsole cold runs from fresh copies — gate f4b47c10 FAIL (13,200 rows),
  falsifier 954f07d3 FINDING (50 stale / 0 phantom), pilot/plain 3ff6aee4
  GREEN-GREEN-GREEN-RED, entrypoint 51b4a711 ALL PASS, contour + portable 9e45b168 ALL PASS
  (cold-detail 1.0, misses 0) / 4fa0d60a UNCHANGED at 320 cycles. uConsole seat receipt
  d20e648f (ts-free deterministic rows).
- Phase 1W: WASI module 6788b9f5 / hello da6de275; pve1 WasmEdge 0.14.1 + Node v22.23.2
  built-in WASI + static wasm3; uConsole static wasm3 riscv64; positive control wasi-ok, 7/7
  cases, four 126/126 agreement 1.0 per runtime; all WASI-LEG-PASS. Gate/pilot/contour/plain
  ship NO WASI ARTIFACTS; recorded, not run under WASI.
- Phase 1K: kvnloo branch head 30d8f534 verified by ls-remote + gh api; 75 tests passed; its
  store 34a3bb19 ran in the kit and stopped at import (approval), exit 1. Recorded read cut
  ec649ad9: 88 tests passed; store a43818a69ce7 pinned; 9e45b168 ALL PASS / 4fa0d60a
  UNCHANGED at 320 cycles. Two compaction-time fixes not at head; /pin harness absent;
  uConsole repo suite not run (pytest absent).
- Phase 2: sealed reports 233b453e / 2e243de4 / 7bbf9eae BYTE-IDENTICAL to
  SEALED-RERUN-20261203.
- Phase 3: kernel identity EXACT x7, lineage intact/valid_dag/fully_verified, CEG valid 8
  claims with the K=10 contradiction needs_human, ledger valid 7 decisions, four schemas
  VALID. Internal evidence rows 3/2/3/2/3/2/3/2/2, zero discrepancies; never public.
- Phase 4: seat ledger written; fleet row documented, not re-run today.
- Phase 5: composition 171 checks, 0 mismatches — ALL RECEIPTS MATCH PRE-REGISTRATION;
  board fold appended; room-turn rewritten and staged.

## Language

The gate's FAIL is the measurement, reported as the honest standing. The word "failure" is
not used about our own process. A pending test is a standing, not a gap in our care.