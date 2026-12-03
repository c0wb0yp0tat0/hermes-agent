# SEALED RERUN — I2b receipt (2026-12-03)

**What:** the I2b sealed re-run — the additive K-sweep re-extracted from `state.db`
(read-only), reproduced, hashed, and filed durably. This closes ASKS-LIST I2b / M1 / K3.

**Run:** 2026-12-03 03:28 UTC · source `file:/root/.hermes/state.db?mode=ro` (4.6 GB,
session `20261128_002902_d1e21915` — 998.8M tokens, 30.3 h, 6 handoffs) · scripts
`band.py` / `mine.py` / `refine.py` (copies filed alongside).

**Reproduced hashes (byte-identical to the pre-run bytes — determinism proven):**

| artifact | sha256 (prefix) |
|---|---|
| mining-report.json | `233b453e33aea5ed…` |
| band-report.json | `2e243de42d1b7ab8…` |
| refine-report.json | `7bbf9eae2029767e…` |

**Determinism proof:** the scripts back the prior run to `*.prerun` before writing;
post-run hashes equal the `.prerun` hashes exactly (233b453e / 2e243de4 both sides).

**Durable home:** this directory (`SEALED-RERUN-20261203/` in the reply-stage tree) —
no longer scratch-only. The draft's §7 "sealed re-run filed (233b453e…/2e243de4…)"
is now true against a durable artifact.

**Ledger effect:** ASKS-LIST I2b → DONE · M1 → DONE · K3 → DONE · FRAMEWORK-BOARD F2 →
Proven-value (rung 3), receipt slot `233b453e/2e243de4`.
