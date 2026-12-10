# OFFLOAD-MANIFEST — LAB-RUN-20261203-REV (old DONE lane)

*Lane offloaded to the private repo archive 2026-12-03 as a receipts-only fold. The lane completed at ~17:58 UTC 2026-12-03; the active FULL run (started 19:09 UTC) supersedes it. Only the two re-creatable checkouts were removed after verification; every receipt, verdict, kit copy, sealed report and work record is preserved here and in the lane ledger.*

## Lane

| field | value |
|---|---|
| lane | `LAB-RUN-20261203-REV` (kvnloo lean-substrate cut — REV addendum) |
| status | DONE (completed ~2026-12-03 17:58 UTC); superseded by `LAB-RUN-20261203-FULL` |
| source | `/root/workspace/drop/rfc143379-20261125-reply-stage/LAB-RUN-20261203-REV` |
| archive | `archive/old-done-lanes/LAB-RUN-20261203-REV/` (this repo) |
| ledger | `MANIFEST.old-done-lanes.md` (647 appended sha256 lines) |
| archived | 647 files / 9,506,504 bytes (9.07 MiB): run verdicts, kvnloo receipts + addendum, kit copies, sealed reports, work records |
| removed after verification | `kvnloo/hermes-agent` (1.7 GiB clone) and `kvnloo/read-cut` (286 MiB checkout) — both re-creatable |

## Re-creatable checkouts removed

| path | size | origin / pin | why removable |
|---|---|---|---|
| `kvnloo/hermes-agent` | 1.7 GiB | `https://github.com/kvnloo/hermes-agent.git`, branch head `30d8f534f1f02eed9fb116fcb11ae7b9cc9165d8` | fresh clone of the fork at the recorded head; clean worktree |
| `kvnloo/read-cut` | 286 MiB | `https://github.com/kvnloo/hermes-agent.git`, read-cut `ec649ad9d0907e7a3d4c98d82f7e3ba6a75f410a` | worktree at the recorded read-cut commit; not an ancestor of the branch head, but present in the fork |

Re-clone / verify:

```bash
git clone https://github.com/kvnloo/hermes-agent.git /tmp/kvnloo-hermes-agent
git -C /tmp/kvnloo-hermes-agent checkout 30d8f534f1f02eed9fb116fcb11ae7b9cc9165d8
git -C /tmp/kvnloo-hermes-agent fetch origin ec649ad9d0907e7a3d4c98d82f7e3ba6a75f410a
git -C /tmp/kvnloo-hermes-agent worktree add /tmp/kvnloo-read-cut ec649ad9d0907e7a3d4c98d82f7e3ba6a75f410a
```

## Key receipts (full hashes in `MANIFEST.old-done-lanes.md`)

| file | bytes | sha256 (first 16) |
|---|---:|---|
| `SUMMARY.md` | 3952 | `663b636aa63aef15` |
| `BOARD-FOLD.md` | 7090 | `ef713f29377ae5de` |
| `COMPOSITION-CHECK.json` | 22977 | `9405f80416649ec5` |
| `COMPOSITION-CHECK.txt` | 62 | `59436f7a64dd26c2` |
| `SEAT-LEDGER.md` | 1604 | `7edf7ae210312af4` |
| `RUN-LOG.md` | 2760 | `056ca6572aa313c0` |
| `PRE-REGISTRATION.json` | 11624 | `6c7c7cea175d291b` |
| `RUN-ARTIFACTS.sha256` | 4610 | `c0535b03ff8aaca1` |
| `KIT-MANIFEST.sha256` | 51467 | `866953dbe6a22085` |
| `PRE-REGISTRATION-ERRATUM.md` | 1350 | `e7f02493fe0711cf` |
| `kvnloo/README.md` | 5346 | `00aec47d21b02393` |
| `kvnloo/HEAD.txt` | 266 | `8e047e2d05dc2785` |
| `kvnloo/ADDENDUM.json` | 3527 | `dc058d799d88b335` |
| `kvnloo/receipts/branch-head-pytest.txt` | 444 | `73e6d28035fda036` |
| `kvnloo/receipts/branch-head-read-restore.txt` | 1485 | `0f78a246a079a5bc` |
| `kvnloo/receipts/read-cut-pytest.txt` | 453 | `5bafae89a1464f4a` |
| `kvnloo/receipts/read-cut-read-restore.txt` | 2632 | `1b2590860f2fddc5` |
| `kvnloo/receipts/SHA256SUMS` | 629 | `8f9044e72acd6f4c` |

## Verification before removal

- `diff -r --exclude=kvnloo/hermes-agent --exclude=kvnloo/read-cut --exclude=.git --exclude=OFFLOAD-MANIFEST.md` source vs archive: empty (647 files byte-identical).
- Every archived file's sha256 is recorded in `MANIFEST.old-done-lanes.md`; the ledger is committed with the archive.
- The active FULL run has its own `kvnloo/hermes-agent` and `kvnloo/read-cut` checkouts and does not reference this lane's removed paths.
- No process held the removed paths open at removal time (checked via /proc/*/fd).
