# WORKER REPRO V1 — the 6609dac cold-run arm (design, not yet executed)

Status: **design draft** — nothing posted, nothing run. Staged as the reproducibility lane for the
RFC #143379 6609dac re-run; the answers here are the two options kvnloo offered in #7236460716 (08:15Z):
post a corrected `6609dac` entrypoint, or make the two changes and post the diff first. This file is the
shape the entrypoint takes.

All hashes below are plain `sha256` of file bytes unless labeled "`sha of the prediction-text block`".
Sources: the staged drop (`PILOT-KIT-PHASE1/`, `PREDICTION-KVNLOO-6609DAC-ROWS.md`,
`KVNLOO-REPLY-DEEP-ASSESS-20261128.md`, `kvnloo-20261128-0815.md`) and the study branch
`study/rfc-143379-rig-20261105` at commit `6609dacba951d51cdd880ac1031e546dd7fac289`
(branch head `9d774ed9c29`; `6609dac` is an ancestor, ~29 commits back — see repo `git log`).

---

## (a) The prediction's publication plan

### Where it lives
- Publish the prediction **in the kit** — the read kit's tree, e.g.
  `studies/rfc-143379-rig/sanity-20261128/PREDICTION-KVNLOO-6609DAC-ROWS.md` — **committed to the study
  branch before the cold run**. The staged copy in the drop is the same bytes;
  `PREDICTION-KVNLOO-6609DAC-ROWS.md` = 1,316 B.
- The thread reply (a **follow-up comment**, not an edit of the posted comment) carries the verbatim
  file, the two hashes below, and a link to the committed kit copy, and says: *the prediction for these
  rows is written, and it commits before the run — here is the file and its hash.*

### What hash
The thread's cited `337e87d1e169b313b387fd6f6c6472a059b4098c474ad760993271549f39e0e7` is **stale**: it is
the hash of an earlier version of the file ("the file moved after the hash was quoted"). Verified this
pass:
- sha256 of the current staged file (`PREDICTION-KVNLOO-6609DAC-ROWS.md`, 1,316 B): `d2016cc0354cb9cf430c15f163e92c66911b8ec5b82192d087b3735e4e9f6209`
- sha256 of the **prediction-text block** (the fenced literal bytes, without fences): `3ea0b253546081f6fe0f99bd1d2705f0b6bf6b189858912904215a03399c26ee`
- sha256 of the **corrected copy** (same bytes, but the header's "committed sha256" line = the fresh
  block hash): `6e68edae95c45d30d570380dde0f554301a5c654504430ff9c6e5b1276e177ce` (still 1,316 B)

The rule from the reproducibility contract is: *prediction commits (public, on the study branch/kit) →
kvnloo runs cold from a fresh clone at 6609dac → he posts the run's sha256 → compare.* The commit
timestamp and the kit's file sha verify the ordering; the run's rows verify the content.

### How the ordering becomes verifiable
1. **Identity check:** the published file's sha equals the posted sha (a cold reader hashes the file he
   downloaded and compares). The file contains the literal rows, so the reader sees the exact expected
   output before running.
2. **Ordering check:** the reader verifies `git log --reverse` on the study branch shows the prediction
   file committed before the entrypoint's run; the run's own sha is posted after the run. If the file
   arrives late or its sha differs, the run must not be compared at all.
3. **Content check (the landing):** the run's output rows are diffed against the literal rows in the
   file: `0/1028 real, 0/6566 nulled | 50/50 50/50 | refused 50/50 acquired 50/50 | fcntl real | 50 trials`.
   A match = the child's pre-registered #141876 re-run landed; a divergence = a receipt entry, never a
   silent failure.

### Exact file + sha256 to post
```
PREDICTION-KVNLOO-6609DAC-ROWS.md   1,316 B
corrected-copy sha256: 6e68edae95c45d30d570380dde0f554301a5c654504430ff9c6e5b1276e177ce
prediction-text-block sha256: 3ea0b253546081f6fe0f99bd1d2705f0b6bf6b189858912904215a03399c26ee   (the committed commitment)
```
Post the corrected file (header's `Committed sha256` line fixed to the fresh block hash) with its full
sha256, and state that the *committed commitment* is the prediction-text block's hash, not the file's
sha256. The staged drop copy's sha (`d2016cc0…`) is the pre-correction artifact; it must not be quoted
as the committed value.

---

## (b) The deterministic-receipt schema

### Deterministic fields (the hashed receipt)
Only these rows go into the hashed receipt file (`6609DAC-RECEIPT-DETERMINISTIC.json`):

| row | expected | why deterministic |
|---|---|---|
| held-open blocked, n/n | `100/100` (field `held_open_blocked_n_n: 100`) | forced by the lock: the reader holds `_file_lock` across the trial; a non-blocking flock from inside must fail with EWOULDBLOCK |
| unheld control acquired | `control_acquired_when_unheld: true` | forced by the lock: no holder → NB flock succeeds |
| non-prefix reads = 0 | `non_prefix_reads_bool: 0` (0/1028 real, 0/6566 nulled) | the fixed store's `read()` under the lock returns the committed snapshot; the writer's appended entries are never visible as non-prefix reads |
| file on disk complete after the race | `disk_complete_n_n: 50/50` | the fixed store's `add()` rewrites the whole file atomically (`os.replace` of the temp file), so at trial end the file is always complete |

Supporting stable metadata (hashed, not scheduled):
```
store_commit: 6609dacba951d51cdd880ac1031e546dd7fac289
store_file_sha: a43818a69ce7dad506f680e8701d7e4e665c73d853b0b4bd2776fa0747a1586a   (48,459 B)
env: macOS, Python 3.15.2, real fcntl
rows: real=1028, nulled=6566, held_open=100, control=1
```
The hashed file is the only artifact whose sha is compared. The JSON key order is fixed (deterministic
serialization, no timestamps, no `natural_observation`).

### Split from the scheduling counts
- **Hashed** (compared): the 4 rows above + the 5 metadata fields.
- **Side file (unhashed, never compared):** the scheduling counts — `inside_attempts`, `blocked_inside`,
  `success_inside`, `reads`, `writes` — exactly the fields of the structural receipt's
  `natural_observation` (`STRUCTURAL-LOCK-RECEIPT-20261127.json`: inside_attempts 18,516, blocked_inside
  15,534, success_inside 2,982, reads 2,155, writes 2,177). Those are wall-clock/thread-scheduling
  numbers: the receipt's sha changes every run, so they must never enter the hash comparison.
- The side file is printed and reported; the hashed receipt is the verification surface.

### Exact hash-comparison shape a cold runner uses
```bash
# 1. store identity gate (entrypoint exits non-zero if the file sha differs)
STORE_SHA=$(sha256sum "$STORE_FILE" | cut -d' ' -f1)
[ "$STORE_SHA" = "a43818a69ce7dad506f680e8701d7e4e665c73d853b0b4bd2776fa0747a1586a" ] \
  || { echo "FATAL: store identity mismatch (expected a43818a6…1586a, got $STORE_SHA)"; exit 2; }

# 2. build the hashed receipt from the deterministic rows only (stable key order)
python3 - <<'PY' > 6609DAC-RECEIPT-DETERMINISTIC.json
import json
r = {"store_commit":"6609dacba951d51cdd880ac1031e546dd7fac289",
     "store_file_sha":"a43818a69ce7dad506f680e8701d7e4e665c73d853b0b4bd2776fa0747a1586a",
     "env":["macOS","python3.15.2","real fcntl"],
     "rows":{"held_open_blocked_n_n":100,"control_acquired_when_unheld":True,
             "non_prefix_reads_bool":0,"disk_complete_n_n":50/50},
     "trials":{"real":1028,"nulled":6566,"held_open":100,"control":1}}
print(json.dumps(r, sort_keys=True))
PY

# 3. hash comparison
ACTUAL=$(sha256sum 6609DAC-RECEIPT-DETERMINISTIC.json | cut -d' ' -f1)
EXPECTED="<posted full sha256 of the deterministic receipt>"
[ "$ACTUAL" = "$EXPECTED" ] || { echo "MISMATCH: receipt hash != posted"; exit 1; }

# 4. content match against the committed prediction rows
python3 - <<'PY'
rows = json.load(open("6609DAC-RECEIPT-DETERMINISTIC.json"))["rows"]
assert rows == {"held_open_blocked_n_n":100,"control_acquired_when_unheld":True,
                "non_prefix_reads_bool":0,"disk_complete_n_n":1.0}, rows
print("MATCH: 6609dac rows reproduced")
PY
```
The run's own sha is posted **after** the comparison; posting the run's hash and then comparing is the
recorded order (the prediction commits before the run, the run's hash after).

---

## (c) Run's portability and identity checks

### Store identity gate
- The run loads `tools/memory_tool_store.py` **at commit `6609dacba951d51cdd880ac1031e546dd7fac289`** —
  the `A41876` / #141876 file, 48,459 B, sha256
  `a43818a69ce7dad506f680e8701d7e4e665c73d853b0b4bd2776fa0747a1586a` (git blob `22c51a51…`).
- The entrypoint computes the sha256 of the store file bytes and **exits with a loud error if it is not
  exactly `a43818a6…1586a`**. The byte count (48,459) is asserted cheaply alongside the sha.
- Do not run from the study-branch worktree without pinning the commit: the branch head
  `9d774ed9c29` has a *different* store file (the worktree's `tools/memory_tool_store.py` is 41,338 B,
  sha `3280e229…`). A fresh clone at the pinned commit is mandatory.

### The kit's arm (what must NOT be used)
- The pilot kit at `a9c65dc4` is the combined store: `PILOT-KIT-PHASE1/memory_tool_store.py` = 56,185 B,
  sha256 `5d9e6632eb1f562a2d08bf5d4b87e9e78735066383b245ca2f4bf5bcb9de9b70`, hard-coding
  `PIN = a9c65dc43db9000e8b6e238b50916aa6fa32ff08` (`STRUCTURAL-LOCK-CHECK-20261127.py`).
- That arm is the phase-1 structural check, **not** the `6609dac` arm. Running the kit arm and comparing
  against the 6609dac rows would be comparing apples to oranges (the kit's four-variant envelope receipt
  is `3ff6aee4…fba9`, a different artifact).

### Portability checks
- **fcntl path:** the store's `_file_lock` uses `fcntl.flock` (macOS/Linux); the harness stubs
  `mt.fcntl = fcntl`, `mt.msvcrt = None` so the lock actually engages. On Windows the store falls back to
  `msvcrt.locking` — the rows below are defined for the fcntl path on macOS, and the env claim
  (macOS + Python 3.15.2 + real fcntl) is part of the record.
- **Python:** fcntl semantics are stable across 3.11–3.15, but the record says 3.15.2; a runner on
  another version must report its version and cannot claim the exact reproduction.
- **Cold clone:** pin the commit (not the branch head), and use a fresh clone so no local state leaks in.
- **Seed/isolation:** reset `MEMORY.md` to the same seed bytes before each trial and isolate
  `HERMES_HOME` per trial; the trial counts (1028/6566/50/50) must be reproducible from that seed.
- **Lock path:** the non-blocking flock is taken on `MEMORY.md.lock` (= `path.with_suffix(".lock")`),
  not on the store file itself (`STRUCTURAL-LOCK-CHECK-20261127.py` line 7, 99).
- **Deliverable shape of the entrypoint:** one command (`python3 6609dac-cold-run.py`), no network,
  no secrets, exit codes 0 (all gates + hashes matched and rows matched), 1 (hash mismatch), 2 (store
  identity mismatch), and a `scheduling-counts.json` side file written but never hashed.

---

## (d) Pitfalls a cold runner would hit

1. **The stale hash.** Citing `337e87d1…e0e7` and looking for that file at the gist/kit links fails
   because the published copy's sha is `d2016cc0…` — and even the file's *text block* sha is
   `3ea0b253…`, not `337e87d1…` (it was the hash of an earlier version). The thread must be corrected
   with the fresh values (part a); a runner who hard-codes the stale hash will always fail.
2. **The wrong store.** Running the `a9c65dc4` combined store (56,185 B, `5d9e6632…`) instead of the
   `6609dac` file (48,459 B, `a43818a6…1586a`) is the most likely silent failure — the kit arm is the one
   in the drop's phase-1 kit, and the reply's rows are on the other store. The sha gate is the identity
   check; **the rows are not** (see 3).
3. **Treating the "non-prefix reads = 0" row as identity-discriminating.** That row is `0` for *both*
   stores (0/1028 real, 0/6566 nulled), so a "pass" on the hashed rows can coexist with the wrong store;
   the stored sha gate (c) is what proves identity.
4. **Baking scheduling counts into the hashed receipt.** Including `natural_observation` (inside_attempts
   18,516 / blocked_inside 15,534 / reads 2,155 / writes 2,177, or any thread-timed count) makes the
   receipt sha change every run — the comparison always fails even when nothing is wrong. Put those
   numbers only in the unhashed side file (b).
5. **Hashing the wrong artifact** — the prediction-text-block hash (`3ea0b253…`) vs the file hash
   (`d2016cc0…` staged / `6e68edae…` corrected) vs the fences-hash (`7f137e02…`). The committed
   commitment is the block hash; the posted artifact hash is the corrected file's hash.
6. **Python-version drift.** The rows are fcntl-portable, but the env claim is part of the record;
   claiming exact reproduction on 3.11/3.13/3.14 with a different store path is a false pass.
7. **The msvcrt branch.** On Windows the store uses `msvcrt.locking`; the rows below are defined for the
   fcntl path on macOS. The runner must record the platform and not claim cross-platform identity.
8. **Locking the wrong file.** The structural row requires an NB `flock` on `MEMORY.md.lock` taken from
   inside `read` (which holds `_file_lock`). Locking the store file itself, or holding the Python lock
   across the store's internal `__exit__`, inverts the refused/acqu
9. **Pinned commit, not branch head.** The branch has moved ~29 commits past `6609dac`; a fresh clone at
   the branch head runs a different store.
10. **Seed and isolation drift.** If `MEMORY.md` is not reset to the same seed each trial, or if the
    store's cache dir is shared across trials, the trial counts (1028/6566/50/50) are not reproducible.
11. **The "disk complete" check point.** The check must run at trial end (after the lock is released and
    the temp+`os.replace` has landed) and inspect the whole file; a mid-trial or partial-file check is
    not the row being predicted.
12. **The commit-before-run ordering.** The prediction file must be committed to the kit **before** the
    run, and the run entrypoint must refuse to execute if the committed prediction file is absent or its
    sha differs — otherwise the "commit on the word" rule is not enforced and the thread's earlier claim
    ("the prediction … is written and hashed") is exactly the kind of unverifiable assertion this lane
    exists to replace.
13. **Posting the run's hash only after the comparison.** The recorded protocol: prediction commits →
    run → hash comparison → post the run's sha. Posting the run's hash before verification is the
    ordering inversion this lane must not repeat.
14. **The repair is a follow-up comment, not an edit.** The posted comment's "prediction is written and
    hashed" was false in the thread; the fix is a new comment carrying the prediction file + the two
    fresh hashes (part a), not a re-edit of the original.

---

## Verification record (what the machine actually returned)

| item | value | basis |
|---|---|---|
| 6609dac store bytes | 48,459 | `git show 6609dac:tools/memory_tool_store.py \| wc -c` |
| 6609dac store sha256 | `a43818a69ce7dad506f680e8701d7e4e665c73d853b0b4bd2776fa0747a1586a` | computed |
| 6609dac git blob | `22c51a511891225a7833c482208bf5db21f8872c` | `git ls-tree 6609dac tools/memory_tool_store.py` |
| pinned commit | `6609dacba951d51cdd880ac1031e546dd7fac289` | `git rev-parse 6609dac` |
| branch | `study/rfc-143379-rig-20261105`, head `9d774ed9c29` | repo status |
| kit (a9c65dc4) store bytes | 56,185 | drop PILOT-KIT-PHASE1/memory_tool_store.py |
| kit (a9c65dc4) store sha256 | `5d9e6632eb1f562a2d08bf5d4b87e9e78735066383b245ca2f4bf5bcb9de9b70` | computed |
| kit STRUCTURAL-LOCK-CHECK bytes | 6,366 | both drop and repo kit copies; sha identical |
| prediction file bytes | 1,316 | drop PREDICTION-KVNLOO-6609DAC-ROWS.md |
| prediction file sha256 | `d2016cc0354cb9cf430c15f163e92c66911b8ec5b82192d087b3735e4e9f6209` | computed |
| prediction-text-block sha256 | `3ea0b253546081f6fe0f99bd1d2705f0b6bf6b189858912904215a03399c26ee` | computed |
| corrected-copy sha256 | `6e68edae95c45d30d570380dde0f554301a5c654504430ff9c6e5b1276e177ce` | computed |
| structural receipt counts | inside_attempts 18,516 · blocked_inside 15,534 · success_inside 2,982 · reads 2,155 · writes 2,177 | STRUCTURAL-LOCK-RECEIPT-20261127.json |
| pilot envelope receipt sha | `3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9` | kit receipt.json sha |

---

*Deliverable: `worker-repro-v1.md` (this file). No posting, no network, no commit performed — the branch
state was read-only, and this design is staged for the pair's word before anything is posted.*
