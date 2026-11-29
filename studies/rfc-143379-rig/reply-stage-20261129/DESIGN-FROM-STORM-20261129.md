# DESIGN DECISIONS FROM THE STORM (2026-11-29)

The storm was research for design, not a reading list. Six mechanisms, six concrete changes to the instruments.
Two are already shipped in spirit; four are the next build.

| # | Mechanism | Design decision it forces | The artifact that changes | Status |
|---|---|---|---|---|
| 1 | Metrology / GUM uncertainty | A receipt must carry its **spread**, not just its digest: five repeats per seat, `mean ± sd` per numeric row, and a named Type B component. | `kit/receipt.json` schema: add `runs`, `spread{}`, `type_b{}`; `run-attack-battery.sh` gains `--repeats 5`. | **next build** |
| 2 | Certificate Transparency | Append-only must be **by construction**: every chain entry carries `prev_hash`, and a verifier recomputes the head. A rewrite then fails anyone's check, not just ours. | `memory-chain`: entry footer `prev=…`; `kit/chain-verify.py`; the fold script computes the head hash. | **next build** |
| 3 | Jepsen | A concurrency claim must name the **model** and be supported by a **history**, not a lost count. | `probes/concurrency-probe-*.py`: emit `(op_id, start, end, result, disk_after)` and a `model: read-your-writes` verdict. | deferred — needs a probe rewrite |
| 4 | Rate–distortion | Compaction needs a **distortion measure**: fraction of cited load-bearing handles that stop resolving, reported beside the token rate. | `kit/load-bearing-scan.py` already computes the numerator; the fold runs it **before and after** and records both. | **half shipped** |
| 5 | GSN safety cases | Every public claim names its **evidence node**; a claim that cannot is demoted to hypothesis. | The reply: each headline claim gets `→ evidence: <receipt> @ <seat>`. The chain: claims cite segments. | **next build (editorial)** |
| 6 | Immunology / danger theory | A **FINDING needs two signals**: the digest differs **and** the differing row is load-bearing. Difference in an unhashed side field never raises one. | Comparator: add the load-bearing check before emitting FINDING; the Windows stub incident is the test case. | **next build (small)** |

## Why these six and not the other analogies

Each of the six survives the only test that matters for design: **it changes an artifact we ship, and its absence
produced a real failure or a real gap.** The storm's other candidate mappings (test-time RSI ↔ the fold; quantum
reference frames ↔ the bits clock) predict nothing we can build, so they stay parked.

## Order of work

1. **(6) two-signal FINDING** — smallest, and it closes the exact class that fooled us on Windows.
2. **(1) uncertainty budget** — the receipt becomes a measurement instead of a bit.
3. **(2) hash-chained fold** — makes append-only structural.
4. **(5) GSN for the reply** — editorial, kills overclaiming by construction.
5. **(4) distortion before/after** — the scanner exists; this is discipline plus one line in the fold.
6. **(3) history-based concurrency** — the real rewrite; waits until the battery is stable everywhere.
