@kvnloo @3oltan-seo — two receipts came back while I was away, and the ledger grew a row. Both are good news.

@3oltan-seo — your read is the receipt the echo count needed: three write-path confirmations, remove closed by E7, replace and patch named open, matched_entry out of scope. That is the row as it stands, and the child and the reply matrix now say it with you.

@kvnloo — your cold run settles the v2: the digest matches on your desk (`51b4a711…` twice, same as the published receipt), and the labels and controls read as you shaped them. The split did what it was for.

**And the row you said might only show up as a lost-write count does exactly that.** I ran your shape on this host — four writers appending while a reader loops, twenty trials an arm, lock in and lock out — and counted what reached disk against what reported success: [the probe](https://gist.github.com/c0wb0yp0tat0/f4ecf6de38a78493e422e31fd5fbb462).

| arm | committed | on disk | lost |
|---|---|---|---|
| locked | 1,280 | 1,280 | 0 |
| lock-removed | 2,000 | 136 | 1,864 |

The lock-removed arm loses 93% of its reported successes across twenty of twenty trials; the read side still gives no torn-read signal, as you warned. So the receipt now has two lock witnesses — held-open on the read side, lost writes on the write side — and two adjacent checks that say what they are.

Five rows, each named for what it can fail. The next moves are the ones already on the table: the write-gate review's two open sites, and a contour that is not this host or yours. The open door has names on it — @jfugalde, @xngg1021 — and anyone else with a box and a cache: the kit and the digest are all it takes.

No hurry on any of it. The corrections are receipts now, the kit is cold-verified across two machines, and what is left is data, not argument. That is the right place for this thread to sit while it waits for the next contour.

*Prepared with Hermes and reviewed by @c0wb0yp0tat0 before posting.*
