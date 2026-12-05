# OFFLOAD-MANIFEST — addons-mutant (stale scratch clone)

*Recorded 2026-12-05 ~08:4x UTC. Stale scratch clone of `kvnloo/hermes-agent` on `memory-chain-doc-addons-116673` at `0cd180ea9a` — the add-on head already folded out of LAB-RUN-20261203-FULL. Its only local content beyond the base is an uncommitted 67-line patch (3,993 bytes; 15 insertions, 22 deletions) that removes the anchor-lock/snapshot behavior in `tools/memory_tool_store.py`. That is a mutant (bug injection), not a fix. The clone is 5 days old, no process has it open, and the patch applies cleanly to the base commit. The patch is archived in full; the clone is re-creatable at the branch head.*

## Lane

| field | value |
|---|---|
| lane | `addons-mutant` (stale scratch clone; not a named lane) |
| status | DONE/stale — no live runner, clean-except-patch, base re-creatable; the only local work is the archived mutant patch |
| source | `/root/.hermes/cache/scratch/addons-mutant` |
| archive | `archive/old-done-lanes/STALE-SCRATCH-CLONES/ADDONS-MUTANT-20261205/` (this repo) |
| ledger | not appended — the one archived file is a derived patch, hashed in the key-receipts table below (the source clone is removed by this fold) |
| archived | 1 file / 3,993 bytes: the full 67-line patch |
| removed after verification | the 1.5G clone (the base is re-creatable at the branch head; the patch is preserved) |

## Verification before removal

| check | result |
|---|---|
| HEAD / branch | `0cd180ea9a98893236a54f968a4f8b2bf7c41d8c` on `memory-chain-doc-addons-116673`; `ls-remote` shows that exact head on `kvnloo/hermes-agent` |
| worktree | clean except `M tools/memory_tool_store.py`; no staged or untracked content |
| patch re-application | `git apply --check` of the archived patch against a clean worktree at `0cd180ea9a` → PATCH-APPLIES |
| fsck | rc=0 (no errors) |
| open handles | 0 fds / cwds; no live runner (the prior `hermes_kernel_runner` is gone) |
| re-creatability | base = `git clone https://github.com/kvnloo/hermes-agent.git` then `checkout memory-chain-doc-addons-116673`; the only local content is the archived patch |

## The archived patch

- path: `raw-receipts/mutant.diff`
- sha256: `a4f28c68f72cc7e88de700f088929e51dd900d6529e7ad1ebd06f29ab0d7540c`
- what it changes: `orphan_doc_names` drops the anchor-snapshot parameter and re-reads the anchor inside the scan; `read` drops the held file lock and calls `orphan_doc_names()` without the snapshot. This is the mutant (lock removed), not the fix — **do not apply it to the live wire or to the PR branch.**
- re-clone / re-apply:

```bash
git clone https://github.com/kvnloo/hermes-agent.git /tmp/addons-mutant
git -C /tmp/addons-mutant checkout memory-chain-doc-addons-116673
git -C /tmp/addons-mutant apply raw-receipts/mutant.diff
```

## Hard lines held

- New archive record only; no public writes beyond the archive commit, no branch deletion, no force-push, no rebase, no history rewrite, no merge to any branch.
- The archived patch is a mutant record, not a fix: no live or PR branch is modified by this fold.
- `/root/workspace/drop/` and the MISSION-MAP are untouched.
- The clone is removed only after this manifest is committed and pushed and the checks above are recorded; the addendum carries the post-removal disk figure.

## Addendum (post-removal)

*Recorded 2026-12-05 ~08:5x UTC, after the commit/push above (manifest commit `d2742d55e0e`). The clone is gone: `rm -rf /root/.hermes/cache/scratch/addons-mutant`, re-checked for open fds/cwds immediately before removal (0 at removal). `df -B1 /`:*

| | free |
|---|---:|
| before removal | 5,611,462,656 B |
| after removal | 7,115,112,448 B |
| freed | **1,503,649,792 B (+1.40 GiB)** |

The clone's apparent size was 1,446,860,850 B; the difference is filesystem block overhead. `df -h /`: 5.3G → 6.7G avail, 93% → 90% used.

**Cumulative result:** after the read-restore lane (2,428,694,528 B) and this stale clone (1,503,649,792 B), the host is at **6.7G free (90% used)** — above the 6G soft threshold, so the headroom-sweep alert should be clear. The remaining large consumers are the live wire clone (`study-pr1`, 784M), the active cron worktree (`repos/hermes-agent`, 3.3G), the private repo clone (1.1G), and the protected model home (`/root/.lmstudio`, excluded by rule) — not old DONE lanes.
