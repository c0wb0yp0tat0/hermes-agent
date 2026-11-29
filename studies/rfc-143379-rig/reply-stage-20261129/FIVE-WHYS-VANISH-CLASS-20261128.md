# FIVE-WHYS — THE Vanish/Contention Class (the session's own machinery friction, 2026-11-28)

The problem: the lane machinery repeatedly lost its working surface to a competing writer —
files and whole directories vanished mid-run (F5/fold dances), the fold-step died on HEAD.lock,
the index vanished, briefs died at launch, steers became unreadable — a class that consumed
most of the session's ops-churn.

## The Five Whys (all measured, none guessed)

1. **Why do files/dirs vanish mid-work?** Because another git writer (the sibling's lanes /
   the watcher / the archiver) performs checkout/reset/clean operations in the SAME worktree —
   the vanish receipts correlate with the sibling's push cadence (the reflog + the mtimes).
2. **Why does the sibling operate in our worktree?** Because there is no worktree-ownership
   discipline: the branch is shared AND the working surface is shared — both the head's
   staging/gate logic and the sibling's automation address the same checkout.
3. **Why is the surface shared?** Because the harness's realm (STUDY — the write-gate, the
   read-roots, the fold) is hardcoded to one clone's path, and the watcher's fold auto-presses
   the branch from whichever clone holds the freshest state — staging, gating, and pressing
   all reach through one checkout.
4. **Why is there no isolation?** Because the fleet grew incrementally: the harness was built
   against that clone; the sibling's automation was added later and never partitioned (no
   per-actor worktree, no lock on the checkout surface, no mutual-exclusion signal).
5. **Why was the gap never closed at the root?** Because every incident got a smaller cover
   instead of a contract: briefs vanished → vanish-immune inline text; presses collided →
   temp-clone folds; steer channels unreadable → study-root copies; index vanished → the
   fold's deterministic commit-phase. Each cover reduced the surface; none removed the
   dependency on a single checkout with multiple writers.

**Root class: SINGLE-SURFACE MULTI-WRITER WITHOUT A CONTRACT** — one checkout simultaneously
serving staging, gating, pressing, and an external writer's cleanup. Every receipted
sub-class (vanish, HEAD.lock, index-vanish, launch-death, steer-wall) is an expression of it.

## The mechanism the root points at (to be storm-verified)

git's own isolation primitive: **per-actor worktrees of the same clone** — `git worktree add`
gives each actor its own working tree, index, and HEAD.lock, while sharing the object store
and refs. If the head's harness rides worktree A, the sibling rides worktree B, and the press
surface is push-only, then: the sibling's checkout/clean CANNOT touch our files (per-worktree
independence), the HEAD.lock class disappears (per-worktree locks), the index-vanish class
disappears, and the vanish-immune/lane-realm/temp-clone covers become optional defense rather
than load-bearing. The storm searches below verify the mechanism, its pitfalls, and the
field's canonical practice before the recommendation rides the word-gated queue.
