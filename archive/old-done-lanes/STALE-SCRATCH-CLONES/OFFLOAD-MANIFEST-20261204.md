# OFFLOAD-MANIFEST-20261204 — stale scratch clone `fleet-branch` (old DONE lane scratch mirror)

*Recorded 2026-12-05 ~02:1x UTC. The lane completed 2026-12-03 16:04:48Z; the clone has been a
stale mirror since. The wire/gauge is `/root/hermes-agent` on `study/rfc-143379-rig-20261105` at
`85180a57b3ad91ad44654bb6a62a586e27985809`; the scratch mirror is not the gauge and holds no
unpushed work (see Verification).*

## Record

| field | value |
|---|---|
| path | `/root/.hermes/cache/scratch/fleet-branch` |
| class | stale scratch mirror of the fleet lane (not the wire, not the gauge) |
| status | DONE — superseded by the wire's later commits; clone redundant |
| remote | `https://github.com/c0wb0yp0tat0/hermes-agent.git` |
| local branch | `work` @ `01bb14a90b9d48c7589a66f5c245149882a2023e` |
| head subject | `FLEET-CYCLE-BODY-20261203T1602Z: composed PR #1 body (RFC #143379 rig study) on the live tip` |
| remote containment | `origin/study/rfc-143379-rig-20261105` contains the head; `git rev-list --count origin/study/.....work` = 0 and `git rev-list --count work..origin/study/...` = 0 (the clone's remote-tracking ref is at the same commit) |
| worktree | clean — `git status --porcelain` empty, no untracked or staged content |
| fsck | clean (`git fsck --no-progress`, no output) |
| submodules | none |
| open handles | 0 — no process had the path open or as cwd (`/proc/*/fd`, `/proc/*/cwd`) at offload time |
| size | 1,683,745,454 B (`du -sb`); `.git` pack 1.07 GiB / 541,638 in-pack objects + 10 loose (404 KiB), working tree the remainder |
| disk before | 4,673,953,792 B avail (66,228,559,872 B used of 74,376,830,976 B) |

## Verification before removal

- `git rev-list --count origin/study/rfc-143379-rig-20261105..work` = 0 — every local commit is on the remote study branch; nothing to lose.
- `git status --porcelain` = empty — no uncommitted work.
- `git fsck --no-progress` = clean.
- `/proc/*/fd` and `/proc/*/cwd` = no open handles / no cwd in the clone.
- The head `01bb14a90b9d48c7589a66f5c245149882a2023e` is an ancestor of the live wire tip `85180a57b3ad91ad44654bb6a62a586e27985809` (it is the FLEET-CYCLE-BODY the wire's later MISSION-MAP rows build on).

## Re-clone / verify

```bash
git clone https://github.com/c0wb0yp0tat0/hermes-agent.git /tmp/fleet-branch
git -C /tmp/fleet-branch checkout 01bb14a90b9d48c7589a66f5c245149882a2023e
```

The full content is on the remote at the pinned commit; no bundle or copy is kept.

## Hard lines held

- New archive record only; no public writes beyond the archive commit, no branch deletion, no force-push, no rebase, no history rewrite, no merge to any branch.
- `/root/workspace/drop/` and the wire untouched by this fold.
- The clone is removed only after the manifest is committed and pushed and the containment/clean-worktree checks above are recorded; the addendum below records the post-removal disk figure.

## Addendum (post-removal)

Recorded 2026-12-05 ~02:1x UTC. The clone is removed and the path no longer exists.
`df -B1 /` before removal: 4,675,452,928 B free; after: 6,473,846,784 B free —
+1,798,393,856 B freed (the removed clone measured 1,683,745,454 B with `du -sb`;
the difference is filesystem block overhead). `df -h /`: 6.1G avail, 91% used.
No replacement clone was created. Re-clone command is above; the pinned commit
`01bb14a90b9d48c7589a66f5c245149882a2023e` remains on the remote study branch.