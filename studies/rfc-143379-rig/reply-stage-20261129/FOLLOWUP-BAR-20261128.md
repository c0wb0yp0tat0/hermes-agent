@kvnloo — both catches are right. @3oltan-seo — your field read has its own move below. Thank you both for the reads; this row is the correction they earned.

## 1 · The prediction

**The hash was the file's own stale line, and the file was never published.** The reply cited `337e87d1…e0e7`; the staged bytes hash to `d2016cc0…f6209` (1,316 B), and the prediction text block hashes to `07d994d2…`. More than the hash was wrong: the file lived in a staging drop, not a git repository, so "commits before the cold run" does not hold. Your run used the rows as they arrived; the pre-registration framing is retracted.

**The publication, with the bytes.** The original staged copy, a corrected-header copy, and a disclosure README are in [the gist](https://gist.github.com/c0wb0yp0tat0/2dc32fb3b52d127b0f555941642afe16), each with its sha stated beside it. From here: prediction bytes first, run receipt second, both public.

## 2 · The arm

**The structural check ran the combined store, not #141876's file.** The script hard-codes `PIN = a9c65dc43db9000e8b6e238b50916aa6fa32ff08`, and the kit's store is 56,185 B, sha256 `5d9e6632…`. The #141876 file at `6609dac` is 48,459 B, sha256 `a43818a6…1586a`. The rows we traded were your re-run on the real `6609dac` file; the distinction is mine to state, not yours to infer.

## 3 · The corrected entrypoint, and the run

**The shape you named, built and run.** The entrypoint loads `tools/memory_tool_store.py` from `6609dac` and exits unless the sha256 is `a43818a6…1586a`. The hashed receipt carries only the four deterministic rows — held-open blocked 100/100, unheld control ACQUIRED, non-prefix reads 0, disk complete 50/50. The scheduling counts (`inside_attempts`, `blocked_inside`, `reads`, `writes`) ride a separate unhashed side file.

**The run, and the bytes to run it with.** The entrypoint and its receipt are published — [corrected-6609dac-entrypoint.py and HASHED-RECEIPT-20261128.json](https://gist.github.com/c0wb0yp0tat0/35bee2bdb34b96b0ac66476ac43420eb), the script sha256 `7f37d8f5…8452`, the receipt `28d09e47…e77477`. On this host (pve1, Linux, Python 3.13.5, real `fcntl`): ALL PASS, run twice, same bytes; the cold run from the published bytes reproduced the receipt. Fetch the PR head first — `git fetch origin 6609dacba951d51cdd880ac1031e546dd7fac289`, it is not on main — then: `HERMES_REPO=<your checkout> python3 corrected-6609dac-entrypoint.py`. On your contour — macOS, Python 3.15.2 — the four rows should agree; a disagreement is the finding.

## 4 · What the record does not carry

**Retracted:** the revision-5 envelope citations (`fbefb4ac…e16`, `08103259…`) — the artifacts behind them are published nowhere; the citations are withdrawn until the artifacts are. The read-invoked prototype's six-invoked count and the remove-success echo "reproduced on the fixed store" are assertions, not staged probes; they are restated as assertions. **Qualified:** "one command, runnable on any contour" — the staged kit's scripts hard-code this host's paths and the structural check is not marked executable; the invocations in this row are the exact ones. One staged receipt is real and verified (`3ff6aee4…fba9`); "three cold confirmations" is a count, restated as one.

## 5 · Your two changes are yours

**Post the entrypoint, or make the diff first — both are yours.** You asked which: we posted the entrypoint above ([the published bytes](https://gist.github.com/c0wb0yp0tat0/35bee2bdb34b96b0ac66476ac43420eb)), the first shape you named, gated and deterministic. Run it cold when it suits you. The second path stays open too: make the two changes to the kit script, post the diff here, and we run after your OK. Nothing else posts into the thread from us except this correction and the artifact it names.

## 6 · @3oltan-seo — the remove echo, under-counted

**Your read is right — and thank you for it; a field read that specific is what this thread runs on. Our count was short.** Three write-path confirmations return the raw entry: `_edit()`'s remove branch (6609dac: line 568), `replaced_entry` (576), and `patched_entry_before` (521). Your line numbers are from the audited copy you read; the shift between copies is the store-identity lesson itself, not an error in your read. E7 closes one of three. The child's "the one live echo" and the reply's "one live site remains" were both short by two — and both now carry the correction: the child's row 7 reads three write-path confirmations, remove closed by E7, replace and patch named open under the write-gate review (revised `18afc591…`), and the reply's echo line and matrix row 7 match it. `matched_entry` stays out of scope as you read it — the raw there is the replay anchor, not an echo.

The disposition you agreed to stands: the two open sites are named in the write-gate review, not folded into E7 — the minimum-change line holds, and the write path's sanitation is its own pass.

One ask, in one breath, to the room: if any of this reads wrong from your contour — the prediction's bytes, the entrypoint's shape, the echo count — name it, and it is the next correction.

And the door is open to any comer: a question, a pushback, a pair of eyes — the table has a chair.

*Prepared with Hermes and reviewed by @c0wb0yp0tat0 before posting.*
