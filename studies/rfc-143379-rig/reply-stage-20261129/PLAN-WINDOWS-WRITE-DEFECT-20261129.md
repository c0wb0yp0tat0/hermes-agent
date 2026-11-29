# THE WINDOWS WRITE-PATH DEFECT — deep plan (think-tank × defect-forensics)

**Status:** hypothesis stage. Nothing here is a verdict. The one measured fact is below; everything else is a
prediction with a decision rule.

## 0. The claim under test, one sentence

> On Windows, the store's atomic write (`tempfile` → `os.replace`) fails whenever another process holds the
> target file open, so a concurrent reader makes writes fail — and on `fcntl` platforms the same pattern
> converges.

**The one measured fact:** on two independent Windows hosts (Avrea Windows 2025, GitHub-hosted
`windows-latest`), the four-arm instrument returned **FINDING** with the same receipt `688e6552…`, and the
writer child's stderr was `PermissionError: [WinError 5] … os.replace(tmp, p)` → the store raised
`RuntimeError("Failed to write…")`. Linux/macOS/handhelds converge 200/200, rollbacks 0.

## 1. The shape — kvnloo's frame, adopted verbatim

His words: *"one row that can fail, one control, and two adjacent checks."* His proposed extension: *"writers
appending while a reader loops, counting what reaches disk… with a lock-removed control next to it."*

| # | Role | What runs | Pass looks like | Fail looks like |
|---|---|---|---|---|
| **R** | **the row that can fail** | Windows + store write path: N writers append while a reader loops **holding the handle open**; count attempted / landed / lost and the final entry count on disk | all attempts land, final count == attempts, zero `WinError 5` | ≥1 `WinError 5`, lost > 0, final count < attempts |
| **C1** | **the control** | the same script on `fcntl` (Linux, same Python) | zero losses, rename never refused | any loss → the script itself is wrong, stop |
| **C2** | **the lock-removed control** (kvnloo's) | Windows, same writers/reader, store variant whose `_file_lock` is a no-op | **if the failure persists**, the lock is not the mechanism — `os.replace` vs open handles is | if the failure vanishes, the lock *is* the mechanism (it holds the handle) |
| **A1** | **adjacent check: no reader** | Windows, writers only | zero failures → the reader is required for the defect | failures without a reader → not a concurrency defect; a general Windows write bug |
| **A2** | **adjacent check: reader that closes between reads** | Windows, reader loops but opens/closes each iteration (no held handle) | zero failures → "held handle" is the discriminator, not "any reader" | failures → open-handle duration is irrelevant; the race window is enough |

## 2. Falsifier and discriminator, stated before the run

**Falsifier of the claim (the run that makes us retract):**
> **A1 fails** — writers with *no reader at all* also produce `WinError 5`. Then the defect is not concurrency;
> it is a Windows write-path bug that the concurrent arm merely exposed first. The reply would be corrected the
> same day.

**Discriminator between the two surviving mechanisms:**
> - If **A2 passes and R fails** → the mechanism is *a handle held open across the replace* (the reader's lock
>   duration), and the fix is to stop holding the handle during writes, or retry the replace.
> - If **A2 also fails** → the mechanism is *`os.replace` itself* on Windows whenever the file is open at the
>   instant of the call; the fix is a replace-with-retry (`MoveFileEx`/`ReplaceFile` with backoff), not a lock
>   change.
> - If **C2 (lock removed) also fails** → the lock is exonerated entirely; the defect lives one layer below it.

**The number that decides:** losses per 100 attempted writes, plus the count of distinct `WinError 5` events.
A single `WinError 5` in 1,000 attempts is a race; 100% is a mechanism. We report the rate, not just the
presence.

## 3. Mechanism spine (think-tank) applied

| Stage | This investigation |
|---|---|
| **classify** | *Platform divergence in an atomic-write primitive*, not a logic bug in the store's rules. The store's semantics are right; the filesystem contract differs. |
| **choose** | The cheapest discriminating experiment first: the 5-cell table above, one script, two OSes. No store edits until the discriminator says which layer to touch. |
| **probe** | `probes/concurrency-io-probe.py` — same file on both platforms; counts attempted/landed/lost; records the exception class verbatim. |
| **evaluate** | Compare against the decision table in §2. A result that does not fit any row is a new question, not a confirmation. |
| **adopt or park** | If confirmed: the finding is *the store's Windows write path is not concurrency-safe*, with a rate and a receipt. If refuted: the finding becomes *the instrument's concurrent arm overstated a Windows quirk*, and the reply paragraph is retracted in the same thread. |
| **standardize** | The row joins the platform matrix permanently (it already has a slot); the discriminator becomes a named check in `instrument-falsification`'s attack battery. |
| **verify** | Re-run R/C1/C2/A1/A2 after any store fix, plus the identity control — the known-good receipt must still be `9e45b168…` on Linux. |

**Meta-review:** the failure mode of this plan is *confirming our own headline*. The one guard is that
**A1 (no reader) can kill the finding**, and it runs **first**, not last.

## 4. Defect forensics — the parent class, not just our row

1. **Cluster from our own evidence (primary, done):** one defect — `os.replace` refused while a handle is open
   → `RuntimeError("Failed to write…")` → concurrent arm non-convergent. Source: two CI job logs, same receipt.
2. **Tracker search (read-only, next):** `gh search issues "WinError 5"`, `"os.replace"`, `"PermissionError"`
   `--repo NousResearch/hermes-agent`; then the same for `memory_tool`, `atomic write`, `concurrent`.
   Search terms come from *our* stderr, never from a summary sentence.
3. **Parent-class hunt:** look for an umbrella issue on Windows file semantics / atomic writes / state.db
   (the digest already named `#147938` — Windows `state.db` snapshot overwrite — as a P0 in the same family).
   If `#147938` and our row share the mechanism (replace/snapshot against an open file), they are **one class
   with two symptoms**, and that is the strongest possible framing for 3oltan and for the maintainers.
4. **Root vs amplifier, dated:** is `os.replace` in the store older than the store split (`6609dac`)? Check
   `git log -S "os.replace" -- tools/memory_tool_store.py`. Root = the primitive and its age; amplifier = the
   multi-agent/concurrent-read usage pattern that made it reachable.
5. **Fix velocity, not existence:** `gh search prs "replace" "windows" --merged` — has anyone touched this
   primitive since the split? An OPEN issue with no merged PR is "unfixed class", which is the honest line.
6. **Verdict frame:** root + amplifier + parent-ticket candidates + one next action.

## 5. Instrument rules this plan must satisfy (instrument-falsification)

- Identity control first: Linux baseline vs baseline ⇒ `UNCHANGED`, `9e45b168…`.
- Negative control: the no-op store ⇒ `FINDING`.
- The new probe binds the bytes it measured (store sha printed) and reports the exception class verbatim.
- A green CI conclusion is not a receipt: every cell must print its own counts.
- If the probe itself holds a handle in a way a real reader would not, say so — and A2 exists to detect exactly
  that.

## 6. Execution order (cheap → expensive)

1. **A1 + R on `windows-latest`** (~3 min) — A1 can kill the finding before anything else is built.
2. **C1 on `ubuntu-latest`** (~2 min) — proves the script converges where it should.
3. **A2 + C2 on `windows-latest`** (~5 min) — the discriminator.
4. Only then: tracker forensics (§4) — read-only, no posting.
5. Only then: a proposed fix shape (retry-with-backoff replace, or release the handle before replace), with the
   same 5 cells as its acceptance test.

## 7. What would make us retract, in public, the same day

- A1 fails (no-reader also fails).
- C1 fails (Linux diverges too — then it is our script).
- The Windows failure turns out to depend on the probe holding a handle no real reader holds (A2 tells us).
- The store's `os.replace` is not the failing frame on a clean re-run (then the traceback was from a stale
  byte, and the receipt must be re-derived).

Every one of those is written down **before** the run, which is the only thing that makes the result worth
anything.
