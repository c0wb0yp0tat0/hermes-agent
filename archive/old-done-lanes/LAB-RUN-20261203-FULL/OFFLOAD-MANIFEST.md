# OFFLOAD-MANIFEST — LAB-RUN-20261203-FULL (old DONE lane)

*Lane offloaded to the private repo archive 2026-12-04 as a receipts-only fold. The lane completed 2026-12-03 19:09:12Z–19:22Z UTC; the composition check passed 236/236 with zero mismatches. Only the three re-creatable kvnloo checkouts were removed after verification; every receipt, verdict, kit copy, sealed report and work record is preserved here and in the lane ledger.*

## Lane

| field | value |
|---|---|
| lane | `LAB-RUN-20261203-FULL` (kvnloo lean-substrate cut — full run) |
| status | DONE (completed 2026-12-03 ~19:22 UTC; composition check 236 checks / 0 mismatches) |
| source | `/root/workspace/drop/rfc143379-20261125-reply-stage/LAB-RUN-20261203-FULL` |
| archive | `archive/old-done-lanes/LAB-RUN-20261203-FULL/` (this repo) |
| ledger | `MANIFEST.old-done-lanes.md` (505 appended sha256 lines) |
| archived | 505 files / 6,776,647 bytes (6.46 MiB): run verdicts, kvnloo receipts + addendum, kit copies, sealed reports, work records |
| removed after verification | `kvnloo/hermes-agent` (1.59 GiB clone), `kvnloo/addons-116673` (1.35 GiB clone), `kvnloo/read-cut` (0.22 GiB checkout) — all re-creatable |

## Re-creatable checkouts removed

| path | size | origin / pin | why removable |
|---|---|---|---|
| `kvnloo/hermes-agent` | 1.59 GiB (1,711,412,644 B) | `https://github.com/kvnloo/hermes-agent.git`, branch `feat/lean-memory-substrate` at head `30d8f534f1f02eed9fb116fcb11ae7b9cc9165d8` | fresh clone of the fork at the recorded head; clean worktree |
| `kvnloo/addons-116673` | 1.35 GiB (1,446,861,396 B) | same fork, branch `memory-chain-doc-addons-116673` at `0cd180ea9a98893236a54f968a4f8b2bf7c41d8c` | fresh clone at the recorded add-on head; clean worktree |
| `kvnloo/read-cut` | 0.22 GiB (236,523,102 B) | same fork, read-cut `ec649ad9d0907e7a3d4c98d82f7e3ba6a75f410a` | worktree at the recorded read-cut commit; clean |

Re-clone / verify:

```bash
git clone https://github.com/kvnloo/hermes-agent.git /tmp/kvnloo-hermes-agent
git -C /tmp/kvnloo-hermes-agent checkout 30d8f534f1f02eed9fb116fcb11ae7b9cc9165d8
git -C /tmp/kvnloo-hermes-agent fetch origin 0cd180ea9a98893236a54f968a4f8b2bf7c41d8c
git -C /tmp/kvnloo-hermes-agent worktree add /tmp/kvnloo-addons 0cd180ea9a98893236a54f968a4f8b2bf7c41d8c
git -C /tmp/kvnloo-hermes-agent fetch origin ec649ad9d0907e7a3d4c98d82f7e3ba6a75f410a
git -C /tmp/kvnloo-hermes-agent worktree add /tmp/kvnloo-read-cut ec649ad9d0907e7a3d4c98d82f7e3ba6a75f410a
```

## Key receipts (full hashes in `MANIFEST.old-done-lanes.md`)

| file | bytes | sha256 (first 16) |
|---|---:|---|
| `SUMMARY.md` | 4,879 | `0b1dda5591efb272` |
| `RUN-LOG.md` | 9,226 | `1f08a2a886ce3eb5` |
| `COMPOSITION-CHECK.json` | 34,120 | `5bf070251e31625b` |
| `COMPOSITION-CHECK.txt` | 62 | `9a75dd851149f560` |
| `RUN-ARTIFACTS.sha256` | 48,819 | `25b376d2cd29d1b3` |
| `KIT-MANIFEST.sha256` | 51,467 | `866953dbe6a22085` |
| `PRE-REGISTRATION.json` | 18,236 | `63f748c14ce9dc91` |
| `kvnloo/ADDENDUM.json` | 5,644 | `7e9c09d4263a17c3` |
| `kvnloo/README.md` | 2,571 | `9cd1ef18da3bb7ae` |
| `kvnloo/HEAD.txt` | 3,290 | `75e9af3a45982352` |
| `kvnloo/receipts/SHA256SUMS` | 552 | `f71fe6c101c290a3` |

## Verification before removal

- `diff -r --exclude=kvnloo/hermes-agent --exclude=kvnloo/addons-116673 --exclude=kvnloo/read-cut --exclude=.git --exclude=OFFLOAD-MANIFEST.md` source vs archive: empty (505 files byte-identical).
- Every archived file's sha256 is recorded in `MANIFEST.old-done-lanes.md` (626 lines for this lane); the ledger is committed with the archive.
- No process held the removed paths open at removal time (checked via /proc/*/fd).
