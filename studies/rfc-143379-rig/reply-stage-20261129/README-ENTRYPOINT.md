# The 6609dac entrypoint, v2 — published 2026-11-28

v2, after @kvnloo's cold-run review (his host: macOS, Python 3.15.2). The published receipt and side file were produced here on pve1, Python 3.13.5 — the receipt carries no env, so the hash holds across hosts:

- env and date moved to the side file — the hashed receipt carries only the deterministic rows and hashes identically across hosts;
- rows 3 and 4 relabeled to what they actually test;
- the placeholder scheduling counters removed (nothing incremented them).

## Files

- `corrected-6609dac-entrypoint.py` — sha256 `eaf31401d07b…`
- `HASHED-RECEIPT-20261128.json` — sha256 `51b4a711cd7e…6c3c`
- `SIDE-ENV-DATE-20261128.json` — the unhashed side file (env, date; never compared)

The store gate: the entrypoint loads `tools/memory_tool_store.py` at `6609dac` from your checkout and exits unless its sha256 is `a43818a6…1586a`.

## Run

```
git fetch origin 6609dacba951d51cdd880ac1031e546dd7fac289   # the PR head, not on main
HERMES_REPO=<your checkout> python3 corrected-6609dac-entrypoint.py
```

Expected: held-open blocked 100/100 (the lock's only row), unheld control ACQUIRED, blocked list clean 0, disk append+parse 50/50, and `RECEIPT_SHA256: 51b4a711…6c3c` — the same hash on every host.

Controls: lock off (`mt.fcntl = None`) → held-open 0/100; threat stub returning a hit → blocked list 1.

## The four rows, named for what they test

held-open is the lock's test; unheld is its control; the blocked list is the threat-scan stub's signature; disk is append and parse, not concurrency.
