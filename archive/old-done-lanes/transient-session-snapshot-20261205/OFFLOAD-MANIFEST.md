# OFFLOAD-MANIFEST — transient session snapshot removal (2026-12-05)

*Recorded 2026-12-05 ~14:5x UTC. This is not an old DONE lane: it is a stale full copy of the live session database, removed to restore headroom. The canonical store (`/root/.hermes/state.db`) remains in place and is the only live session store.*

## Removal record

| field | value |
|---|---|
| path | `/root/.hermes/cache/scratch/solar-session-tail.db` |
| class | transient session-DB snapshot — redundant copy of `/root/.hermes/state.db` (not a lane, not a clone) |
| status | stale, unreferenced, strict subset of the live DB |
| size | 4,935,389,184 B (4.60 GiB); mtime 2026-12-05 13:36:01 UTC |
| sha256 | `079501bc7d8627ccc8c20b958a79f09c28f72a3df92c2ccb7b38540c5eb656e7` |
| content | 271,440 messages / 4,952 distinct sessions; max ts 2026-12-05 13:34:50 UTC; `pragma integrity_check` = ok |
| containment | `ATTACH` live; 0 of 271,440 message ids missing from `state.db` (strict subset) |
| live store at removal | 272,118 messages / max ts 2026-12-05 14:47:06 UTC |
| handles | 0 open fds, 0 cwds at removal (`/proc/*/fd`, `/proc/*/cwd`) |
| disk before | 2,126,815,232 B free (98% used) |

## Verification before removal

- `sqlite3 ... 'pragma integrity_check'` → `ok`
- `ATTACH '/root/.hermes/state.db' AS live; SELECT count(*) FROM messages WHERE id NOT IN (SELECT id FROM live.messages)` → `0`
- No process had the path open or as a cwd (`/proc/*/fd`, `/proc/*/cwd` = empty)
- The canonical store is untouched; this removal does not modify `state.db`
- Companion `solar-session-full.txt` (1,473,336 B, a separate text export) is left in place

## Hard lines held

- No changes to the live store or any lane; no public writes beyond this archive record; no branch deletion, force-push, rebase, or history rewrite.

## Removal

- `rm /root/.hermes/cache/scratch/solar-session-tail.db` after this record was committed and pushed; the path no longer exists.

## Addendum (post-removal)

*Recorded 2026-12-05 ~14:5x UTC.* `df -B1 /` before → after: 2,126,815,232 → 7,061,954,560 B (+4,935,139,328 B = +4.60 GiB). `df -h /`: 2.0G avail, 98% used → 6.6G avail, 91% used. The 6G soft line: **met** (7G per `df -BG`).