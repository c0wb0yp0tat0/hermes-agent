# The contour variant — the evidence, shipped with the kit

Everything below is re-derivable from this directory's bytes by anyone.

## The named change (one line-class, byte-verified)

`diff probes/read-restore-cycle-probe.py probes/read-restore-cycle-probe-contour.py`:
27 changed lines, ALL inside the cold-detail corpus block (the `CONTOUR` constant and
its single use at the write/check site). No other line differs.

- base twin sha256: `414ea6e94abe62e1fb48e11b4c29e7a1f6702d868977bc3e0d7ad0eec70d6997`
  (this is the shipped `probes/read-restore-cycle-probe.py`, pinned store 6609dac)
- variant sha256:  `43e2b634348cef4a4eb4e5a87d6605c26cfd9854a17a278566ffb9a612a70fbe`

## The determinism evidence (three cold runs, fresh copies)

| run | RECEIPT_SHA256 | result | DELTA_RECEIPT_SHA256 | result |
|---|---|---|---|---|
| 1 | `9e45b168282a9b97…` | ALL PASS | `4fa0d60ad81ef84e…` | UNCHANGED |
| 2 | `9e45b168282a9b97…` | ALL PASS | `4fa0d60ad81ef84e…` | UNCHANGED |
| 3 | `9e45b168282a9b97…` | ALL PASS | `4fa0d60ad81ef84e…` | UNCHANGED |

Deterministic because: fixed corpus (no `random`, no clock reading in the hashed rows),
fixed store (sha-gated `a43818a6…`), fixed cycles (320), and the receipt hashes only
deterministic rows — `SIDE-ENV-DATE` rides the unhashed side file.

## The base comparison (the receipts did NOT move)

The BASE instrument's published receipts are the SAME two digests — `9e45b168…` ALL PASS
and `4fa0d60a…` UNCHANGED — because the corpus class is not in the hashed row set. The
identity comparison controls for the store itself. So the claim "the corpus changed, the
receipts did not move" is: variant receipts == base receipts, byte-for-byte, three runs
each side (base rows are the published 6609dac reading at `9e45b168…`).

## The falsifier's negative control

The cold-detail gate is `>= 0.9` (the pilot's falsifier). A corpus class that breaks the
store would print `cold_detail_resolution < 0.9` and the run would report FINDING, not
ALL PASS — the gate is an actual threshold on an actual measured row, not a trivially
satisfied constant. The variant corpus achieving 1.0 (20/20) is the honest measurement:
the store's read path resolves every detail regardless of the detail's shape.

## The identity control

`probes/fix-delta-probe.py` is the base instrument's comparator, shipped unchanged:
it re-runs the same store and cycles and asserts DELTA UNCHANGED (the resolution floor
`0.003125` is the comparator's own constant). Its role in the variant is identical to
its role in the base — the control that proves the store did not move between runs.
