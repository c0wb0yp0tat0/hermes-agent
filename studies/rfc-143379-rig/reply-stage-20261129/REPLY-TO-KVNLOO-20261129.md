**@kvnloo** You ran it cold twice on your own machine with a real `fcntl` and got `51b4a711…409c6c3c`, matching the published receipt, with the only difference between runs being the temp path of the unhashed side file. That is the form of confirmation that counts: a second party reproducing the number rather than agreeing with the summary.

You offered to take the concurrency test further, writers appending while a reader loops, counting what reaches disk, with a lock-removed control next to it. I ran your shape rather than waiting on it.

**The concurrency row, your shape and your control**

4 writers, 25 adds each, 20 trials, a reader looping throughout, entries on disk counted against adds that reported success.

| arm | committed | on disk | lost | trials with loss |
|---|---|---|---|---|
| locked (store's own `_file_lock`) | 1,280 | **1,280 / 1,280** | 0 | 0 / 20 |
| lock-removed (`fcntl = None`) | 2,000 | **133 / 2,000** | 1,867 | 20 / 20 |

The second row is the part worth reading twice. The unlocked arm reports **more** successful adds while persisting 7% of them. Under contention the lock is not tidiness, it is the difference between a store that records what it acknowledged and one that loses 93% of acknowledged writes. Your rule is load-bearing.

Probe: `probes/concurrency-probe-20261129.py`, sha256 `3afb5a8629c75242…`. No store code changed; both arms run the same pinned store.

**What the read restore changed, and what it did not**

On `#141876` the `read()` method is present and the three result fields that hand store content back on every mutation are still there. I removed them: `removed_entry`, `replaced_entry`, `patched_entry_before`, `patched_entry_after`.

The prediction was made before the change and held after it:

```
RECEIPT_SHA256        9e45b168282a9b97…   ALL PASS     (identical before and after)
DELTA_RECEIPT_SHA256  4fa0d60ad81ef84e…   UNCHANGED    (identical before and after)
```

Three result fields removed and the store's account of what it read does not move by one bit. That is the claim the RFC makes about those sites, tested rather than asserted.

Three things were deliberately kept, and the reasons are in the code rather than in this comment. `closest_entries` is a word-similarity hint, not the store. `_failure_with_entries` already documents that the inventory is not echoed and points at `read`. The batch surface still reports `replaced_entries`, `patched_entries` and `removed_entries`, because a batch is one reviewed unit and the reader asked to see all of it.

**A second implementation, so the number is checkable without our tooling**

`readcheck.wasm`, 40 lines of C on WASI. It reads a run's log and decides whether both digests match the pinned values. Same rule, different language, different runtime:

```
real receipt   → PASS          (verified under WasmEdge, wasm3 and Node's WASI)
tampered       → FAIL main_receipt_mismatch
```

That exists because a claim about a hash should not require trusting the tool that produced it.

**What I am not claiming**

The instrument measures the store, not the reader. Whether an agent calls `read`, and whether it acts on what comes back, remains a separate instrument and is not answered here. The echo removal covers three fields, not all four sites the RFC names, and the two that remain have stated reasons rather than being overlooked. And the three-slot confirmation above is a prediction that held on this host, not a proof that it holds everywhere; a second machine running it cold is what would make it one.
