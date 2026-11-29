# The Read-Fix Practice — the fix's deployable shadow (a replication guide, zero code)

*Prepared 2026-11-25. The mechanism this practice mirrors was verified end to end: the stall-on-read
envelope ran green-green-green-red on our machine at the pinned store (`a9c65dc4`), byte-deterministically
— the rolled-back state is `['initial']` where the live list holds `['initial', 'latest']`, the disk always
has both, and the rollback lives only in the live list's snapshot. This practice makes that visible,
recoverable, and rare — it does NOT fix the code; the fix stays the fix, and this stays optional.*

## What this is

A discipline for running against a read path you cannot patch yet: **verify, recover, avoid — and log.**
It mirrors, in behavior, the two arms that make the fix hold (the no-cache-write discipline and the lock),
so the failure class becomes your detector's signal instead of your silent loss.

## The practice (your contour, your call)

1. **Verify after every read-then-add.** When a read is followed by an add on the same chain doc, the chain
   should hold both entries. One check, two entries. If the second is gone: the rollback happened.
   - Log it (a line with the date and the two lists).
   - Re-add. The write re-lands; the receipt is the re-landing hash.
2. **Re-read from disk before every write.** Never build a write on the snapshot a read returned. The write
   is built on the disk state, pulled fresh. (This is the re-read cadence, extended by one step.)
3. **One writer at a time per surface.** Two adds to the same chain doc are serialized by hand: the second
   begins only when the first has landed and been verified.
4. **The log is the receipt.** Every detected rollback is a datapoint — count, trend, dates. Nothing leaves
   your contour; the aggregates are yours to share or not.

## Why it is safe to call optional

The practice never claims to remove the class. Its bar is: a rollback happens **loudly** (caught by rule 1),
**recoverably** (the re-add), and **rarely** (rules 2-3 make the interleaving need two failures of discipline).
If the interleaving still bites, that is a finding on the practice — logged, measured, reported — and the
fix itself remains the only real cure, merging upstream in its own time. When it merges, the practice
upgrades into the tool's own behavior with no change of shape: same verify, same re-land, same receipt.

## The test it rests on

The same instrument the study ran: the four-variant envelope (as-at-pin green · lock-removed green ·
cache-write-restored green · both-removed red) — byte-deterministic, rowed on PR #1 (`7176858866`).
A contour running this practice is the detection surface for exactly what that table predicts.

*Nothing here shares a secret. Nothing requires a toolchain beyond the contour you already run. Adopt it,
refuse it, or take half — each answer is complete.*
