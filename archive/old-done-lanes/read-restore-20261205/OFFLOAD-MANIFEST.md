# OFFLOAD-MANIFEST — read-restore-20261205 (old DONE lane scratch)

*Recorded 2026-12-05 ~08:2x UTC. The lane completed 2026-12-05 05:39Z (three checks, 40/8, kernel CEG); only the 8-seat wasi-bench remains, and it reads the archived LAB-RUN-20261203-FULL wasi-record, not these clones. The run record calls the scratch worktrees throwaway; this fold preserves the raw receipts and removes the re-creatable clones.*

## Lane

| field | value |
|---|---|
| lane | `read-restore-20261205` (PR #141876 judge-head battery + restore-read-action verification) |
| status | DONE (run-record 2026-12-05 ~05:39Z: 4-head 8-cell battery, 10-test leak battery, 88 memory tests, 40/8, kernel CEG; 8-seat wasi-bench pending, scratch-independent) |
| source | `/root/.hermes/cache/scratch/kvnloo-memv3-check` — one blobless clone plus its 5 lane worktrees |
| archive | `archive/old-done-lanes/read-restore-20261205/` (this repo) |
| ledger | `MANIFEST.old-done-lanes.md` (6 appended sha256 lines) |
| archived | 6 files / 21,689 bytes: 4 per-head receipts, the judge-battery run-log, and the carrier leak-battery harness |
| removed after verification | base clone (745,110,528 B) + 5 lane worktrees (295,289,195 + 296,695,525 + 236,531,189 + 473,054,224 B for the two judge-battery worktrees and their receipts) — table below |

## Verification before removal

| path | HEAD | remote pin / containment | why removable |
|---|---|---|---|
| `kvnloo-memv3-check` (base) | `b89aa5ea826839235144e1e04bf10b0a6d116e45` | `kvnloo/hermes-agent` `main`; re-clone of the fork at `origin/main` | base clone only; re-creatable |
| `head-a12b5846` | `a12b584668d146ff538c409ec9dab3c787ea2ea9` | `kvnloo/hermes-agent` `feat/lean-memory-substrate` head (`ls-remote` exact) | lane build; re-creatable at the branch head |
| `pr-final` | `aa5651688d9efbd135068ab717db336e55ec9ae8` | `c0wb0yp0tat0/hermes-agent` `fix/restore-read-action` head (`ls-remote` exact) | final PR head; re-creatable from the branch |
| `prhead-57fcfc22` | `9424292459a498bca78c4b4b4647ed1df65c4aaa` | first force-push, replaced by `aa5651688d`; `git fetch owner 9424292459…` succeeds | broken intermediate (import fix amended); re-creatable by SHA |
| `judge-battery/head-57fcfc22` | `57fcfc221044663844b293fbae2875f7b8077233` | pre-rebase PR head; preserved in the live wire clone `/root/hermes-agent` and the study clone `/root/repos/c0wb0yp0tat0/hermes-agent` | superseded by `aa5651688d`; not needed for re-run (a12b5846 reproduces 6/8) |
| `judge-battery/e8-d9c10e` | `d9c10eac65e775fd99d71668507d65bc8360e051` | `kvnloo/hermes-agent` `fix/restore-read-action-e8` (branch deleted); `git fetch origin d9c10e…` succeeds | E8 build; re-creatable by SHA |

All six paths: `git status --porcelain` empty (0 dirty), `git fsck` rc=0 (dangling trees are the usual blobless-fetch artifacts, no errors), and 0 open fds / cwds (`/proc/*/fd`, `/proc/*/cwd`) at removal time. No submodules. The clone is blobless (packed objects + fetched commit objects), so removal frees the working trees and the pack, not source that only exists locally.

## Re-clone / verify

```bash
# base
git clone https://github.com/kvnloo/hermes-agent.git /tmp/kvnloo-memv3-check
git -C /tmp/kvnloo-memv3-check checkout b89aa5ea826839235144e1e04bf10b0a6d116e45

# lane builds
git -C /tmp/kvnloo-memv3-check worktree add /tmp/head-a12b5846 a12b584668d146ff538c409ec9dab3c787ea2ea9
git -C /tmp/kvnloo-memv3-check worktree add /tmp/pr-final aa5651688d9efbd135068ab717db336e55ec9ae8
git -C /tmp/kvnloo-memv3-check worktree add /tmp/prhead-57fcfc22 9424292459a498bca78c4b4b4647ed1df65c4aaa
git -C /tmp/kvnloo-memv3-check worktree add /tmp/e8-d9c10e d9c10eac65e775fd99d71668507d65bc8360e051
# judge-battery/head-57fcfc22 is 57fcfc22…, present in the wire/study clone; re-clone it from there
# if the pre-rebase tree is ever needed again.
```

## Hard lines held

- New archive record only; no public writes beyond the archive commit, no branch deletion, no force-push, no rebase, no history rewrite, no merge to any branch.
- `/root/workspace/drop/` and the MISSION-MAP are untouched by this fold.
- The clones are removed only after this manifest is committed and pushed and the containment/clean-worktree/no-open-handle checks above are recorded; the addendum records the post-removal disk figure.

## Addendum (post-removal)

*Recorded 2026-12-05 ~08:3x UTC, after the commit/push above. Remote tip verified: `e27a54cb6e8` on `study/rfc-143379-rig-20261105` (ls-remote).*

The five paths are gone: `kvnloo-memv3-check`, `head-a12b5846`, `pr-final`, `prhead-57fcfc22`, `judge-battery` (each re-checked for open fds/cwds immediately before `rm -rf`; 0 at removal). `df -B1 /`:

| | free |
|---|---:|
| before removal | 3,184,840,704 B |
| after removal | 5,613,535,232 B |
| freed | **2,428,694,528 B (+2.26 GiB)** |

The lane's apparent size was 2,046,680,661 B; the difference is filesystem block overhead. `df -h /`: 2.9G → 5.3G avail, 96% → 93% used.

Left deliberately:

- `/root/.hermes/cache/scratch/addons-mutant` (1.5G): a live `memory-chain-doc-addons-116673` clone at `0cd180ea9a` carrying an uncommitted 37-line memory-tool mutant diff (the anchor-lock/snapshot removal). Not a documented DONE lane and the diff is not recorded anywhere — export/commit it before any removal; that is the precondition, not this fold.
- `/root/.hermes/cache/scratch/study-pr1` (784M): the live wire clone; not a lane.
- The remaining large consumers are active study state or protected model homes (`/root/.hermes/tools`, `/root/.hermes/state.db`, `/root/.lmstudio`), not old DONE lanes.

**Result:** 5.3G free (93% used), above the 5G disk-alert threshold; the 6G soft threshold is not cleared — the next lane candidate is `addons-mutant` only after its uncommitted diff is exported.
