# The concurrency row — kvnloo's proposed shape, with the lock-removed control (2026-11-28)

Four writers call `add()` while a reader loops `read()`; after the writers finish, the
entries on disk are counted against the adds that reported success. Lost = committed - disk.
Locked arm: the store's own `_file_lock`. Control: `mt.fcntl = None` (the store's no-lock
branch). Store pinned at `6609dac` (sha256 `a43818a6…1586a`); no store code changed.

| arm | adds reported committed | on disk | lost | trials with loss |
|---|---|---|---|---|
| locked | 1,280 | 1,280 | 0 | 0/20 |
| lock-removed | 2,000 | 136 | 1,864 | 20/20 |

Environment: pve1, Linux, Python 3.13.5, real `fcntl`; 4 writers × 25 adds × 20 trials per arm.
The locked arm's committed count is below 2,000 because the store's file budget refuses some
adds once the file reaches its limit — those are refusals, not losses; every add that reported
success is on disk. The lock-removed arm loses 1,864 of 2,000 reported successes: the
last-writer-wins rollback, at 93%.

Read side: no output-level torn-read signal appeared in either arm (the reader's entry range
stayed within what was committed); the lost-write count is the write side's signal, as kvnloo
predicted.
