# kvnloo lean-substrate cut — cold on our bench (2026-12-03, REV addendum)

**What this is.** Operator feedback #2: test the room's designs, do not only acknowledge them.
This addendum was ordered after the main pre-registration seal; the expectations come from the
operator's order (branch `feat/lean-memory-substrate` on `github.com/kvnloo/hermes-agent`; the
named read cut `fe5a5264` + `ec649ad9`; read-restore `9e45b168…`/`4fa0d60a…` at 320 cycles,
or the plain `3ff6aee4…`), not from a result. UTC stamps are on every console.

## Head verification (before any test)

- `git ls-remote https://github.com/kvnloo/hermes-agent.git refs/heads/feat/lean-memory-substrate`
  → `30d8f534f1f02eed9fb116fcb11ae7b9cc9165d8`.
- `gh api repos/kvnloo/hermes-agent/branches/feat/lean-memory-substrate` → the same sha.
- Clone: `kvnloo/hermes-agent` at that head, fresh, single branch. `studies/` is absent.
- `fe5a526414c6b11f981c99ab78c8e9902c51bcb7` and `ec649ad9d0907e7a3d4c98d82f7e3ba6a75f410a`
  exist in the fork and were fetched, but they are **not ancestors of this branch head**
  (the head has diverged: merge base `681346296c…`, behind 1 / ahead 21,637). The branch head's
  `tools/memory_tool_store.py` is `34a3bb19…`, and a grep finds **no `MemoryStore.read` and no
  `chain_docs`/`orphan_docs`** at that head. We therefore tested two things and kept them
  separate: the branch head as found, and the recorded read cut at `ec649ad9`.
- The named read cut's store bytes are the pin: `ec649ad9:tools/memory_tool_store.py` sha256
  `a43818a69ce7dad506f680e8701d7e4e665c73d853b0b4bd2776fa0747a1586a`, identical to the
  `6609dac` pin the kit gates on.

## Receipts

| leg | result | receipt |
|---|---|---|
| branch head `30d8f534`, own tests, cold | **75 passed** in 4.75s: `tests/tools/test_memory_tool.py`, `tests/tools/test_memory_tool_schema.py`, `tests/agent/test_compaction_recovery_pointers.py` | `receipts/branch-head-pytest.txt` |
| branch head read-restore, 320 cycles | **BLOCKED AT IMPORT**, exit 1: the head's store imports the `approval` runtime package, which the kit's isolated cache does not carry. Store `34a3bb19…`, unverified binding. This is the receipt of what ran; the branch head was not standalone in the cold instrument | `receipts/branch-head-read-restore.txt` |
| recorded read cut `ec649ad9`, own tests, cold | **88 passed** in 4.11s: `tests/tools/test_memory_tool.py`, `tests/tools/test_memory_tool_schema.py` | `receipts/read-cut-pytest.txt` |
| recorded read cut `ec649ad9`, read-restore, 320 cycles | store `a43818a6…` **pinned**; instrument `9e45b168…` **ALL PASS**; comparator `4fa0d60a…` **UNCHANGED**; exit 0 | `receipts/read-cut-read-restore.txt` |
| two compaction-time fixes named in kvnloo's proposal | **NOT PRESENT at this branch head** — no `chain_docs`/`orphan_docs` code or test, and no compacted `memory(action='read', doc=…)` stub test. The branch's own compaction recovery-pointer test ran in the 75. His probes will be run the moment they land; we did not run them and do not claim them | this file + `receipts/branch-head-pytest.txt` |
| `/pin` #113309 acceptance (4× compaction, 100% pins verbatim, removal control) | **NO RUNNABLE HARNESS** on this branch or in the kits; no `113309` reference, no pin-survival test. The test is pre-registered and waits its harness | this file |

Suite weight: 75 tests in 4.75s on pve1. The uConsole did **not** run the repo suite: it has no
`pytest` (and no `uv`), and the seat gets no system-wide install for this addendum. Its own
phase-1 and WASI legs are measured in `../uconsole-20261203/`.

## Reading, without smoothing

- The named read cut is real and is exactly the pinned bytes: `ec649ad9`'s store is `a43818a6…`,
  and the cold kit returns the expected `9e45b168…`/`4fa0d60a…` at 320 cycles. That is a
  byte-determinism result on this seat, not an independent measurement and not a claim about
  the rest of the cut.
- The branch head as found is a different, newer tree. Its store does not carry the restored
  `read`, and it imports a runtime package (`approval`) that the kit's isolated cache does not
  carry, so the cold instrument stops at import. That is a finding about a moving branch head,
  not a verdict on kvnloo's design; his own test suite at that head is green (75 passed).
- The two compaction-time fixes and the `/pin` harness are not on this head. Their tests are
  pending stand­ings, not gaps in our care. We will run them when they land, cold, from a fresh
  clone, and the receipts will follow the artifacts.
- What we can say in the room: we ran his branch cold with its receipts, and we ran the read cut
  he named. The branch head moved or diverged; we kept the two rows separate rather than claim
  the whole cut ran as one.

## Files

- `hermes-agent/` — the branch clone at `30d8f534` (also carries the fetched `fe5a5264`/`ec649ad9`).
- `read-cut/` — the detached worktree at `ec649ad9d0907e7a3d4c98d82f7e3ba6a75f410a`.
- `kit-branch/`, `kit-read-cut/` — fresh portable-instrument-kit copies used for the two runs.
- `receipts/` — the UTC-stamped consoles above, plus `SHA256SUMS` and `HEAD.txt`.
- `ADDENDUM.json` — the operator order, the verified head, and the expectations as a dated,
  post-first-seal addendum (not part of the original sealed pre-registration).