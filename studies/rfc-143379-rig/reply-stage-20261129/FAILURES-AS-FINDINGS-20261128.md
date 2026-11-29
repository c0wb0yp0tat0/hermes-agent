# FAILURES-AS-FINDINGS — the wave's failures, each written as a measurement (2026-11-28)

The pair's law: failures are findings. Every failure below carries its class, its measured
arc, and the finding it produced — nothing papered over, nothing repeated blind.

## F1 — the realm mispoint (wave 1, three lanes died ARTIFACT MISSING)
Class: dispatch-side (the head's), not the transport's. Measured: the harness's realm is
/root/workspace/repos/hermes-agent (STUDY L33 — write-gate, read-roots, git checks, fold all key
on it); the first briefs pointed at the other clone. Every absolute write refused the study
prefix; the READ-GATE could never open; riders aborted.
Finding: the realm is the contract — briefs must carry the harness's own STUDY prefix; the
gate's refusal IS the diagnostic (never "the lane failed" when the path failed the prefix).

## F2 — the logs-dir miss (re-arm launch, three instant exits)
Class: staging. Measured: the .err redirects died at bash level ("No such file or directory")
before the harness ran — the logs dir hadn't been created in the harness realm.
Finding: pre-fire checks must include the redirect path, not just the brief/artifact paths.

## F3 — the stepfun 4-hour stall (wave 1 and P3 both died at this seat's calls)
Class: transport timeout (the harness has NO per-request timeout — a request that never returns
freezes the rider indefinitely). Measured: rounds 0-3 completed; one API call never returned
(~4h in wave 1; ~15 min until the kill in P3).
Finding: the seat is not the reliable variable (same model, same provider, two stalls); the
harness needs a per-request deadline (a word-gated hardening candidate). The kill protocol
works: 15 min frozen -> kill -> rescue.

## F4 — the vanished .git/index (MORE-3OLTAN's commit died)
Class: shared-clone contention (a competing git writer in the harness clone: HEAD.lock errors,
MISSION-MAP auto-merge conflicts, a vanished index). Measured: the lane's commit surgery
(rm index, read-tree, cacheinfo, add -f, reset) could not recover; the fold's deterministic
commit-phase ran instead.
Finding: the harness clone is contested ground — in-place lane commits are fragile; the
temp-clone fold is the standing press pattern.

## F5 — the vanished artifact files + a vanished logs dir (P3 + the wave)
Class: the fold's checkout/stash dance removes worktree copies; whole dirs can vanish under the
same contention. Measured: P3's artifact existed at write time (scribe WITNESS-ROW), vanished
before its commit; the logs2 directory itself disappeared under the running process (its log
handle went to an unlinked file).
Finding: WORKTREE IS NOT A STORE — a lane's artifact exists only where it's asserted: the
scribe cell + the witness hash. The rescue protocol (below) is the canonical recovery.

## F6 — the scribe get endpoint 500s on the wrong payload (two rescue attempts failed)
Class: API contract. Measured: {"cell": ...} -> 500; the harness's own client sends
{"memory_name": <rig-basename>} (its write-time assert stores content under that key).
Finding: the endpoint's request shape lives in the harness's client, not in guesses — read the
client before touching the API (the same class as the dispatch-label and the lock-path
artifacts: measure the contract, then act).

## THE RESCUE PROTOCOL (the finding that turned a dead lane into a landed verdict)
1. A lane's write asserts its bytes into the scribe cell (rig-<basename>) and logs a witness
   row (filename | first-16-hex of the content sha | HEAD | realm).
2. If the artifact file, index, or commit are lost: POST /get_memory with
   {"memory_name": "rig-<basename>"} + the JSON Content-Type header.
3. SHA-match the retrieved bytes against the witness hash — a full match is the landing's
   byte-verification (P3: 2b8178f1a9c9e5bb === 2b8178f1a9c9e5bb, 5,020 B, pressed as 867f03e3).
4. The die's receipt (round log, kill time, ARTIFACT state) rides with the landing row.

## The P3 landing that failures made (the finding-written verdict, for the archive)
P3-EIGEN (stepfun seat) delivered 5,020 B: four instrument candidates — Invariance-Spectrum
Report (decay eigenvalues per content class), K-Window Eigenvalue Filter (spectral truncation
for recency), Fleet Cadence Resonance Detector (provider-rotation resonance), Read-Restore
Eigenvector Bookkeeper (pins as explicit eigen-axes) — plus the falsifier formalization:
"cold-detail >= 90%" becomes the verbatim class's eigenvalue >= 1.0 under the read-restored
harness. Its landing was a rescue; the rescue was a design property; the design property is
now a documented protocol.
