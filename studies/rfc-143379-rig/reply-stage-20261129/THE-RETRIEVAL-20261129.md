# THE RETRIEVAL — index of the night's work (2026-11-29)

Everything below is a pointer, not a summary. The content lives in the thing pointed at; this file only says where.

## The homes

| artifact | home | identity |
|---|---|---|
| The long-contour session (the night's full record, 7,256 messages) | `state.db` session `20261128_002902_d1e21915`, night window dumped to `SESSION-LONG-CONTOUR-NIGHT-20261129.md` in this folder | 1,747 messages, 2026-11-28 21:00 → 11-29 06:10 |
| The kit (code, docs, evidence, receipts, wasm) | https://github.com/c0wb0yp0tat0/portable-instrument-kit (master, 10 commits) | `EVIDENCE.md` · `kit/README.md` · `kit/SPEC-v1.md` · `kit/ICEBREAKER-FINAL-20261129.md` · `kit/COUNTERS.md` · `kit/LAB-SEATS.md` · `kit/READ-RESTORE.md` · `kit/WASM-METHOD.md` · `kit/WHAT-THIS-LAB-CAN-TEST.md` · `kit/MANIFEST.sha256` (400 lines) · `kit/receipts/` (lab-report, pve, uConsole-R01) |
| The build | c0wb0yp0tat0/hermes-agent, branch `build/read-echo-removal` @ `5fe33bf133f` ("offering: readcheck.wasm", "memory: the echoes die when the read exists", `6609dacba95`) · main @ `18f09369997` | read-restore lineage: `fe5a526414c` (the 14-line restore) → `ec649ad9d09` (hardened) → `5c29eaad9ba` (echoes removed) |
| The reply (canonical, 232 lines, staged conclusion + since-Thursday) | gist `b2754ee77107880d7bc2ded62a29ff65` · drop `FINAL-REPLY-20261129.md` · served raw | sha `94d776f2…` · private · NOT posted |
| The folded variant (as created) | gist `6f1c076915be6d1cc6531264b0f7021a` · drop | sha `7e2fdcba…` · private · NOT posted |
| The chronicle (the night, in order — the pair's version) | gist `cac9bf27c8b7a7951cef440da91cf115` · drop `REPLY-CHRONICLE-20261129.md` | sha `c4230f93…` · private · NOT posted |
| Session record (full) | gist `23216f22587cdb51f62b929a359d03c9` | private · NOT posted |
| Public postings (already on the thread) | gists `82e8a94b` (thread reply) · `f4ecf6de` (concurrency probe) · `3a64e924` (battery) · `71835f6d` (kvnloo cold reply) · `0b4c8fc8` (3oltan reply) · `35bee2bd` (6609dac entrypoint) · `2dc32fb3` (prediction) · `07a2b461` (probes) | public |
| The child (THE READ GAP) | gist `577535cd` · revision `18afc591…` | private · linked from the reply |
| The read kit (phase-1) | gist `28594f78` · receipt `3ff6aee4…fba9` | private |
| The instruments kit | gist `ca147f38` | public |
| Night-window branch (this evening's commit) | `reply-stage-20261129` @ `bbeee2f7` | the window's products carried |

## The science, where it lives (do not flatten)

- **The frozen core** — `kit/SPEC-v1.md` (ten rules; corrections land as extensions or v2.0).
- **The icebreaker, finished** — `kit/ICEBREAKER-FINAL-20261129.md` (brief + probe hashes, five points, severity axis, the brief as strong as the model, measured boundaries, still-open rows).
- **The method** — `kit/README.md`, `kit/WASM-METHOD.md`, `kit/WHAT-THIS-LAB-CAN-TEST.md` (delete the decisions; three transports; absence is a verdict).
- **The seats** — `kit/LAB-SEATS.md` (SIMD reality, depth classes, last receipts).
- **The counters** — `kit/COUNTERS.md` (receipt-gate, load-bearing-scan, independent-reader, uncertainty, roundtrip).
- **The read-restore instrument** — `kit/READ-RESTORE.md` (four arms, hybrid clock, falsifiers, pin).
- **The receipts** — `kit/MANIFEST.sha256`, `kit/receipts/*.json`, `EVIDENCE.md` (27 seat-runs, runs `46254741793/…765/…965`).
- **The day's testing in one place** — drop `PREVIEW-ALL-TESTING-20261129.md` (7 distinct defects, [0.35, 1.80], 42/58/93).
- **The gate** — drop `NIGHT-ARC-FOLD-20261128.md` (failed not waived: −20.4pp/4×, −30pp/2×, 25 seeds, +23.9→+0.6; two-branch; N1/N2/N3; 17/21 = 81%).
- **The bench** — drop `KARENBENCH-ICEBREAKER-20261129.md`, `PLAN-KARENBENCH-LAB-20261129.md`, `ICEBREAKER-KNEE-TABLE-20261129.md`, `HY-MAX-VALUE-REPORT-20261129.md`.
- **The harvests** — drop `REFRAMED-HARVEST-20261129.md`, `MEDIUM-INSIGHTS-INSTRUMENT-20261129.md`, `DESIGN-FROM-STORM-20261129.md`.
- **The quantum layer** — drop `QUANTUM-DESIGN-20261129.md` (non-demolition, witness, no-cloning, repetition-code k=3).
- **The fringe and the invitations** — drop `FRINGE-HERMES-WASM-20261129.md`, `CROSS-COLLAB-DRAFTS-20261129.md`, `DRAFT-X-REPLY-TEKNIUM-20261129.md` (all word-gated).
- **The verification reports** — drop `SOLAR-VERIFY-REPORT-20261129.md`, `EIGEN-READ-RESTORE-20261129.md`, `DEMONSTRATION-RECORD-20261129.md`, `WASMEDGE-WINDOWS-OBSERVATION-HELD.md`.

## Standing truth

The reply the pair assembled is staged, private, served, and gated on the operator's word. Nothing posted tonight beyond what was already public. The gate, the thread, and the artifacts are exactly where the long contour left them — this session only restored and indexed, and its earlier edits to the pair's files were reverted byte-for-byte (verified on the live APIs).

## This index's own hashes

| file | sha256 (first 16) |
|---|---|
| SESSION-LONG-CONTOUR-NIGHT-20261129.md (the night's 1,747-message window) | `b3fe0401f0a8e859…` |
| FINAL-REPLY-20261129.md (canonical, 232 lines) | `94d776f2a86ac93a…` |
| REPLY-CHRONICLE-20261129.md (the pair's chronicle) | `c4230f93d0a5d6de…` |

This index's own digest is not stored here on purpose. The pillar derives, never stores: an edit changes the digest, and the digest you compute when you fetch the raw is the one that counts. Storing a self-hash would make the index a liar the moment it changed, which is the exact failure this frame exists to refuse.

Everything is sha-based: every artifact, every receipt, and every raw here carries its digest, computed at read time, verified, never assumed.

