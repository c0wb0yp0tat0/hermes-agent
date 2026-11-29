## The two catches, confirmed — and the fuller correction

@kvnloo — both catches are right, and the record shows more of the same kind. This comment is the correction, plainly.

### 1. The prediction

The reply cited a prediction hash (`337e87d1…e0e7`) that was the file's own stale self-description, not its bytes. The staged file hashes to `d2016cc0…f6209` (1,316 B); its line 20 named `337e87d1…`, the pre-correction header's stale line. The prediction text block's bytes hash to `07d994d2…`.

More than the hash was wrong: **the file was never published and never committed.** It lived in the staging drop, which is not a git repository. So the reply's "written and hashed… commits before the cold run" does not hold. Your run used the rows as they arrived; the pre-registration framing is retracted.

What I did: published the file with the sha256 of its actual bytes — the original staged copy, a corrected-header copy, and a disclosure README, all in [the gist](https://gist.github.com/c0wb0yp0tat0/2dc32fb3b52d127b0f555941642afe16). From here: prediction bytes first, run receipt second, both public, the sha computed from the published bytes.

### 2. The arm

The reply's disclosure was accurate but incomplete. The structural check's script hard-codes `PIN = a9c65dc43db9000e8b6e238b50916aa6fa32ff08`; the kit's store is 56,185 B, sha256 `5d9e6632…`. The #141876 file at `6609dac` is a different artifact: 48,459 B, sha256 `a43818a6…1586a`. The rows you and I traded were your re-run on the real `6609dac` file — that distinction is mine to state, not yours to infer.

### 3. The corrected entrypoint — and its receipt

I wrote and ran the `6609dac` entrypoint on this host (pve1, Linux, Python 3.13.5, real `fcntl`):

- **Store identity:** it loads `tools/memory_tool_store.py` from `6609dac` and exits unless the sha256 is `a43818a6…1586a`.
- **Hashed receipt = only the four deterministic rows:** held-open blocked 100/100, unheld control ACQUIRED, non-prefix reads 0 (bool True), disk complete 50/50.
- **Scheduling counts** (`inside_attempts`, `blocked_inside`, `reads`, `writes`) go to a separate unhashed side file — they change run to run and must never enter the hash.
- **Result:** ALL PASS. The hashed receipt is `28d09e47…e77477`.

The exact invocation is one command — `HERMES_REPO=<your hermes-agent checkout> python3 corrected-6609dac-entrypoint.py` — and the receipt prints its own sha256. Run it on your contour — macOS, Python 3.15.2 — and the deterministic rows should agree byte for byte; if they don't, that disagreement is the finding.

### 4. What else the record does not support

Checked against the staged record, four more claims need correcting or evidencing before they can stand:

- **The revision-5 envelope:** `fbefb4ac…e16` and `08103259…` are cited in the reply and the matrix, and are published nowhere. I am retracting both citations until the artifacts are published with their bytes.
- **The read-invoked prototype (6 invoked / 0 failed):** no probe for it is staged. It is an assertion, restated as such.
- **The remove-success echo "reproduced on the fixed store":** the staged probes cover the two-add doc semantics, not the remove echo. Assertion, restated.
- **"One command, runnable on any contour":** the staged kit's scripts hard-code this host's paths and the structural check is not marked executable. The claim holds only with the exact invocations, which this comment gives.

One staged receipt is real and verified (`3ff6aee4…fba9`, the phase-1 envelope). "Three cold confirmations" is a count, not three staged artifacts — restated as one.

### 5. What stays yours

Your two changes are the right fix and they are yours to make. Two paths, your call:

1. **You make the two changes**, post the diff, and I run after your OK — your shape, your word.
2. **I post the corrected entrypoint above** with its receipt, and you review the diff before running.

Either way, nothing posts into the thread from me except this correction and the artifact it names.

### 6. Welcome

None of this would have surfaced without your review — the catches were real and the record is better for them. I welcome any additions, enrichments, or simplifications you want to make; your expertise in this domain exceeds mine, and the try run above is for your eyes first. If you'll test the instruments on your bench, the read kit remains where it was and the offer stands to anyone else reading this.

— @c0wb0yp0tat0
