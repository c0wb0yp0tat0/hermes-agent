# kvnloo — lean-memory-substrate branch and its recorded read cut (Phase 4)

Checked live at 19:18–19:19 UTC: `git ls-remote` and `gh api` both return
`30d8f534f1f02eed9fb116fcb11ae7b9cc9165d8` for `feat/lean-memory-substrate`,
and the fresh clone's local HEAD equals it. The recorded read cut
`ec649ad9d0907e7a3d4c98d82f7e3ba6a75f410a` is checked out separately.
No new probes have landed since the prior run; the head is unchanged.

| leg | result | receipt |
|---|---|---|
| branch head suite | **75 passed** in 4.74 s (3 test files) | `receipts/branch-head-pytest.txt` |
| branch head read restore | store `34a3bb19…`, `ALLOW_UNVERIFIED_STORE=1`; **blocked at import** — `ModuleNotFoundError: No module named 'approval'`; exit 1 | `receipts/branch-head-read-restore.txt` |
| read cut `ec649ad9` suite | **88 passed** in 4.29 s (2 test files) | `receipts/read-cut-pytest.txt` |
| read cut read restore | store `a43818a69ce7…` **pinned**; instrument `9e45b168…` **ALL PASS**; comparator `4fa0d60a…` **UNCHANGED** at 320 cycles | `receipts/read-cut-read-restore.txt` |
| **#116673 add-on branch** `memory-chain-doc-addons-116673` at `0cd180ea` | new anchor-snapshot probe **10/10** with the fix; reverse-applied fix control **0/10**; selected four memory test files **91 passed** in 7.96 s | `receipts/addons-116673-pytest.txt`, `receipts/addons-116673-mutant-control.txt` |
| `/pin` 34/34 suite | **acknowledged** — prior first-hand: 12 acceptance + 5 frame + 2 cross-session + 15 matrix at `1d3048d82d` (`VETTING-LEDGER-20261125.md`, PIN-REPLICATION-GUIDE `5a490b5e`) | acknowledgement only in `ADDENDUM.json` |
| `/pin` #113309 branch-side add-on harness | **pending** — no harness on the branch or in the kits; pre-registered, waits its harness | `ADDENDUM.json` |

The lean head `30d8f534` still does not carry the two named compaction-time
fixes. One of them has landed on a **different** branch: kvnloo's #116673
add-on `memory-chain-doc-addons-116673` at `0cd180ea` builds `chain_docs` and
`orphan_docs` from one snapshot under the anchor lock. Its new probe ran 10/10
with the fix and 0/10 with the fix reverse-applied (the mutant control), and
the selected four memory test files passed 91/91. The compacted-stub fix is
not at that head or on that add-on branch; it waits its cut. No new probes have
landed on the lean head itself. The uConsole repo suite was not run (pytest
absent); the uConsole phase-1 and WASI legs are in `../uconsole-20261203/`.

`ADDENDUM.json` carries the full record; `receipts/SHA256SUMS` hashes every
receipt file.