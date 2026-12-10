# THE GATE — the K-recency full-envelope kit (RFC #143379)

One command: `sh RUN.sh`. Synthetic, deterministic, local-only — no network, no
production store, nothing outside this directory (it writes `results/` beside
itself). Runtime: a few seconds of CPU on any Python 3.8+.

## What it measures

The RFC's long-session compaction gate: does the K=10 recency window protect
exact-literal recitation at 300+ cycles, against the K=0 (no-window) baseline,
judged worst-case across the full 4×–8× band?

- Grid: 25 seeds (0–24), cycles 10–400 (10..300 step 10, plus 320/350/400),
  ratios `[2,4,5,6,7,8,16,32]`, K in {0, 10}. 13,200 rows.
- Delta per cell = score(K=10) − score(K=0), from the raw scores.
- The letter: cycles ≥ 300, ratios 4×/5×/6×/7×/8×, **minimum** delta over all
  cells; one sub-zero point = **FAIL**.
- The named baseline: K=0 returns the no-window compression floor `1/ratio`,
  no decay (the 2026-11-08 seam-registered baseline; no silent redefinition).

## The instrument (derived, never injected)

`probes/probe.py` — the fixed aged-literal probe (the scope bug repaired: the
quoted literal's age grows with the session; windows are empty at cycle start;
`scoping_test.py` proves the leak class fails and the cut carries no state).
Constants are the machinery's own (FLOOR/LOHA-ACD tables untouched; `demand_age`
is the named baseline). One variant line: the ratio list carries the full band
`[2,4,5,6,7,8,16,32]` — the protocol's "close the grid" rule (5×/6×/7× are part
of the 4×–8× band), which is the grid the published receipt records.

## The prediction (committed before any run)

The gate's deterministic signature at 300c+ (age ≥ 14 > K=10 ⇒ the window
recovers nothing; the floor is strictly better):

| ratio | min == mean |
|---|---|
| 4× | −25.00 pp |
| 5× | −20.00 pp |
| 6× | −16.67 pp |
| 7× | −14.29 pp |
| 8× | −12.50 pp |

Verdict: **FAIL** — K-window protection on the long-session stream is zero;
the gate stays unticked until a run that says otherwise lands.

## The receipt (published 2026-11-30, the record's row 13)

- `results/sweep.csv` — 13,200 rows, sha256
  `f4b47c106a75d534ae0d8a4290e42474c4f620ae438dffaa82d4c56b6611c050`
- gate leaf: `{"verdict": "FAIL", "n_rows": 13200}`

`RUN.sh` reproduces those exact bytes (verified byte-identical on 2026-11-30)
and prints `RECEIPT MATCH: CONFIRMED` when the run's sha256 equals the committed
one, `DIVERGES` otherwise.

(History, not current: the receipt was named `sweep_age_fixed.csv` when the record
was published; the shipped artifact has always been `results/sweep.csv`, and that
is the file `RUN.sh` hashes.)

## What it touches, what it costs

- Touches: a `results/` directory beside it; nothing else. No store, no
  lock, no prompts, no network, no secrets, no other repo.
- Costs: the CPU seconds of one deterministic sweep; the receipt carries no
  wall-clock at all.
- It states its own perturbation: it IS the instrument whose result it
  reports — a divergence from the committed receipt is a probe-revision
  difference, recorded as such, never silently absorbed.
