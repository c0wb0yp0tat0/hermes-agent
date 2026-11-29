# INSTRUMENTS — the pilot's testable instruments (2026-11-28)

The pilot's instruments, each a candidate and none a commitment. Each row says what it tests, its
status, and the falsifier that would prove it wrong. Run what interests you; the receipts travel on
request.

## The read instruments

| instrument | tests | status | falsifier |
|---|---|---|---|
| the read kit — the phase-1 pilot | the store's read path on any contour, one command | candidate, runnable | a contour where the receipt does not reproduce |
| the read-invoked counter | whether the read is called at all (vs read-failed) | candidate | invoked = 0 while the session claims restore |
| the structural lock check | the lock's presence, both directions | candidate | a pass where the structural row and the output row disagree |

## The compaction lenses (N1–N3)

| instrument | tests | status | falsifier |
|---|---|---|---|
| N1 the two-N window | retention across two windows, not one | candidate | whole-corpus carry below the window's bar |
| N2 the retention latch | reserved literals surviving the rewrite | candidate | a latch that holds where the field's does not |
| N3 the tiny-aged-fact axis | the seam's lost facts (tiny and old) | candidate | a seam where the lost facts are neither |

## The clock-work six

The problem-of-time lens (Barontini's cold-atom test under a thin optical barrier; Kiefer & Zych's
"Entropy as a Clock"): time read from a system's own state, not an external tick.

| instrument | tests | status | falsifier |
|---|---|---|---|
| the internal clock | the record's own aging as the clock | candidate | the rate does not separate the classes it orders — already observed: the kept-rates are flat 0.26–0.42 across the four classes |
| the drift gauge | the record against its representation, per compaction | candidate | a summary that contradicts the record while the gauge reads zero |
| the synchronization hierarchy | the anchor as external reference, the chain as internal; the lock order | candidate | a single-lock writer that clobbers |
| the barrier probe | the anchor/chain wall and what crosses it unaccounted | candidate | the orphan edge, the remove echo — already observed |
| the tabletop mini-universe | the kit at small scale; the contours as the multi-unit test | candidate | a tabletop pass that fails the 300-cycle field |
| the proper-time ledger | each entry's age, order, origin; the pin as a second witness | candidate | a summary contradicting a pin |

## The probes and bookkeepers

| instrument | tests | status | falsifier |
|---|---|---|---|
| the Read-Restore Eigenvector Bookkeeper | pins as explicit eigen-axes; projection error per class | candidate | the axes that should stay invariant drift |
| the K-recency probe | the window's gain at 300+ cycles, 4×–8× | failed (the probe's scope bug), not waived | a sub-zero point at 300+ |
| the bookkeeper | the read-gap class across the backlog | candidate (a tracker, not a gate) | the class-fit fails on a new issue |

## The one line

Candidates, not commitments. The read kit is the pilot's runnable entry; everything else is a lens
with its falsifier. Ask for a receipt and it travels.
