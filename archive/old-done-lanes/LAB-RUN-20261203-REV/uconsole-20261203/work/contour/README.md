# READ-RESTORE CONTOUR — the phase-1 instrument, shaped to the contour's detail class

**What this is.** The verified read-restore instrument (pin `6609dac`, sha-gated store
`a43818a6…`, the same four arms and the same receipt scheme) with ONE named variant: the
cold-detail corpus is drawn from the URL/encoding/export convention class (percent-encoding,
markdown-link extraction, CSV column shapes) instead of the generic `detail-{n}` literals.
Synthetic, deterministic, fixed 20-row corpus — no randomness, nothing from any real
contour. A frame change is a new pin: the variant is named in the probe's docstring and in
this README; the base instrument's receipts do not move.

**The prediction, committed before any run.** The variant changes only the corpus class;
the store, the arms, the gates and the receipt scheme are identical to the verified
instrument. Therefore the prediction is: the same verdict shape as the base — cold-detail
survival ≥ 90% (the falsifier), miss_total 0, stale/phantom 0, concurrency converged,
add-refused under pressure, null arm stable, DELTA UNCHANGED. The receipt sha will be
recorded here from the first cold run and gated thereafter, exactly as the base kit gates
`9e45b168…` / `4fa0d60a…`.

## One command

```sh
sh RUN.sh                          # CYCLES=320 by default; PYTHON=python3
```

(or `SETS`/`CYCLES`/`REPEATS`/`HERMES_REPO` env overrides, same as the base kit).

## The pin (the store)

The probe fetches `tools/memory_tool_store.py` at `6609dacba951d51cdd880ac1031e546dd7fac289`
(sha-gated `a43818a69ce7dad506f680e8701d7e4e665c73d853b0b4bd2776fa0747a1586a`). A checkout
that has that commit:

```sh
git clone --depth=1 https://github.com/c0wb0yp0tat0/hermes-agent.git
cd hermes-agent
git fetch --depth=1 https://github.com/NousResearch/hermes-agent.git refs/pull/141876/head
HERMES_REPO=$PWD sh /path/to/this-kit/RUN.sh
```

or `STORE_FILE=/path/to/memory_tool_store.py` for falsifier tests.

## The receipts (2026-11-30, staged)

| row | sha | meaning |
|---|---|---|
| instrument | `9e45b168282a9b97…` (320c, store 6609dac) | ALL PASS — cold-detail 1.0 (20/20), miss 0, stale 0, phantom 0, concurrency converged, pressure refused, null stable |
| identity control | `4fa0d60ad81ef84e…` | DELTA UNCHANGED — same store, same cycles |

**Receipt identity is the finding:** the contour corpus changed, the receipts did NOT move —
byte-identical to the base instrument's receipts. The instrument measures the store, not
the corpus class. A different digest here means a different store, a different cycle count,
or a real finding — check them in that order.

## What this does not claim

- It measures the store's read path, not the reader; whether an agent calls read and uses
  the result are separate instruments.
- It is not a fix; it is the testable run of the fix, so the fix's claim travels as a
  receipt instead of a paragraph.
- The contour-shaped corpus is synthetic; it says nothing about any real contour's content.
