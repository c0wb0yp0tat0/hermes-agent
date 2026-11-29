# The two counters (and when to use them)

Two cheap instruments that close the classes the 2026-11-29 harvest named. Neither needs a model, a key, or a
network call.

## 1. `receipt-gate.sh` — delivery is proven, not concluded

The class: a CI job concludes **success** while every command inside it printed `not found` and produced nothing
(Debian 11, 2026-11-29: `git: not found`, `curl: not found`, zero receipts, job green).

```bash
# in a workflow step, after running the thing:
bash kit/run-attack-battery.sh > battery.log 2>&1 || true
bash kit/receipt-gate.sh battery.log 'RECEIPT_SHA256: [0-9a-f]{64}' 7
```

- Exits **1** if the token is absent or appears fewer times than required.
- Prints the matching lines, or the tail of the log when it fails.
- The token must be a hash of measured rows, never a literal: a gate that a hardcoded `echo` can satisfy is not a
  gate. Test that with a mutant that echoes the known-good digest.

## 2. `load-bearing-scan.py` — compression must not eat what is cited

The class: compaction discards the load-bearing text and leaves a placeholder that *looks* like a citation
(`SKILL_PRUNED`), so the loss is invisible.

```bash
python3 kit/load-bearing-scan.py --text /root/workspace/master-page/memory-chain
python3 kit/load-bearing-scan.py --text <session-dump> --json --fail-on-stale
```

Reports:
- **load-bearing handles** — sha/commit/receipt handles appearing in ≥2 files. A handle another document cites
  is load-bearing: its definition must survive compaction verbatim.
- **pruning markers** — bracketed `[SKILL_PRUNED … name='x']` placeholders, split into **resolvable** (the named
  skill still exists → reload it) and **dangling** (the name resolves to nothing → the content is gone).

Baseline on the chain, 2026-11-29: 206 files, 33 handles, 1 load-bearing handle, **0 markers** — i.e. the chain
itself carries no stale markers, which is the honest result and the number to watch over time.

## Why these two and not six

The other four mechanisms from the harvest are either already policy (dual-polarity segments), already measured
(the anchor bookkeeping), or parked with a reason (row 7). These two are the ones that turn an invisible loss into
a number, which is the only thing that changes a decision.
