# CONTRADICTIONS — the ten rows this arm must never be able to claim

Each row is a sentence the artifact once contradicted. The `check` column is executable
(`checks.py`); a row without a check is still a row, and prints `NOT-RUN` rather than
disappearing. The vocabulary is fixed and the three states are never pooled:

| state | means | counts as |
|---|---|---|
| `PASS` | the bytes decide it and agree | a check that ran |
| `FAIL` | the bytes decide it and contradict | a divergence, exit 1 |
| `NOT-RUN` | the bytes needed are not in this kit | a declared stratum, never green |

PIK precedent (c0wb0yp0tat0/portable-instrument-kit @ master): `README.md` L43-45 — a seat
that cannot obtain a runtime *records a gap and still counts its other checks*;
`LAB-SEATS.md` L52 — *a queued job is `pending`, not `green`*; `EVIDENCE.md` L76-85 — report
per stratum, never a single pooled pass rate, because one green on one stratum is not
evidence.

| # | the contradiction | check | decidable here |
|---|---|---|---|
| CF-1 | "the arm is the store" — a fork presented as the pinned metric. The arm must be a distinct file and the store must match its byte pin. | `checks.cf1` | yes — both digests |
| CF-2 | "the published receipt" — the arm writing `results/sweep.csv` (or `sweep_age_fixed.csv`) and calling it the published artifact. | `checks.cf2` | yes — path absence |
| CF-3 | "0 is a measurement" — `distinct_kept` / `aged_recital` are undefined at k=0, yet 6,600 k=0 rows once carried `0`, which reads as a survival result. They are written empty. | `checks.cf3` | yes — every k=0 row |
| CF-4 | "the arm passed the gate" — the meter delta at 300+ is negative by construction, so an arm's own PASS is not the gate letter. The letter stays FAIL on the literal. | `checks.cf4` | yes — recompute from rows |
| CF-5 | "the metric was re-declared in the arm" — a local `cycle`/`demand_age`/`Window` makes the store decorative. The metric is imported. | `checks.cf5` | yes — AST |
| CF-6 | "aged_recital=1 at 300+ means survival" — four causes (real survival, window re-entry, seed collision, measurement bug); none may be asserted without a recorded triage. | `checks.cf6` | only when an event exists; else NOT-RUN |
| CF-7 | "distinct_kept=10 at 300+ is survival evidence" — it is an identity of the construction (`len(set(window))`), and the identity test (force `demand_age` to 10000, column must not move) is a test of the **published** metric. This kit ships the fork, not `probe.py` at `b39d2046`; testing the fork would say nothing about the published claim. **NOT-RUN, declared, never claimed.** | `checks.cf7` | no — subject absent |
| CF-8 | "the digest is the receipt" — a sha256 with no producing command proves only that bytes exist. Both digests are recomputed from measured rows and the command is `sh RUN.sh`. | `checks.cf8` | yes — recompute |
| CF-9 | "one artifact, two names" — the published `results/sweep.csv` (`f4b47c10..`) and the README's `sweep_age_fixed.csv` were presented as the same receipt. Deciding it needs both, and neither ships here. | `checks.cf9` | no — artifacts absent |
| CF-10 | "FAIL exits 0" — a failing check that returns success is advisory. `arm.py` returns 1 on FAIL and `RUN.sh` propagates the code without masking. | `checks.cf10` | yes — source + exit path |

## Reading the run

`checks.py` prints one row per flag, then `n PASS / n FAIL / n NOT-RUN` with the NOT-RUN ids
named. A `NOT-RUN` is not a hole to be filled by prose later: it is what the kit cannot
decide, stated where the decision would have been. If a future kit ships `probe.py` at the
published pin, CF-7 becomes decidable and **must** be run — the row does not get to stay
NOT-RUN once its subject is present.
