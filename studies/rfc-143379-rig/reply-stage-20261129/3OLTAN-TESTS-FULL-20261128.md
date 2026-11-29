# 3OLTAN-TESTS-FULL — the complete test matrix, every site measured (2026-11-28)

The three field points + kvnloo's row-3 demonstration + the new instruments' prototypes, run
against the fixed artifact (a43818a6…1586a) and the installed runtime, all with receipts.

## The matrix

| # | 3oltan's ask | Test | Result | Receipt |
|---|---|---|---|---|
| P1a | sanitize scope: the read's two paths | read view with a legacy threat entry | SEALED — `[BLOCKED: …]` marker, blocked index [1], threat text absent | S0: entries [legit-one, BLOCKED, legit-two], blocked [1] |
| P1b | the echo sites' leak (the half-closed hole) | S1 no-match error / S5 over-budget error | CLOSED BY SHAPE — the fixed store's failure responses carry NO entry echoes (keys: success/error(/usage); the over-budget error points to action='read') | S1 keys [success,error] · S5 keys [success,error,usage] |
| P1c | the leak 3oltan predicted, "just past the read" | S3b the REMOVE confirmation echo | **FOUND, LIVE — the one open site**: the remove-success response quotes the matched raw entry text — the raw BLOCKED content reaches the model-facing surface | S3b: success true, response contains the threat text, file clean after |
| P2 | Windows lock real | structural 50/50 + live-held on native msvcrt py 3.14.7 | PASS (earlier today) — 50/50 both directions; live probes refused while read() ran | the three-contour verification |
| P2b | kvnloo's row 3: only the structural check can tell | the nulled-arm live race (120 probes racing reads, real vs nulled lock) | DEMONSTRATED — real 45/120 refused vs nulled 0/120; output rows identical both arms (30/30 ok) | live-race counters |
| P3 | read-invoked counter | prototype (wrapped read + failed counter) | WORKS — invoked 6 / failed 0 after six reads; the three states readable (restored / broken / not-called) | prototype counters |

## The findings behind the matrix

- F-P1: the fixed store seals the read side BY SHAPE (failure shapes have no echoes) — the
  sanitize filter is one layer; the shape is the other.
- F-P1c: the remove confirmation is the SINGLE open echo: it quotes the matched entry text.
  Fix direction (child-edit candidate E7): the confirmation quotes the SANITIZED marker or
  omits the entry text — the echo sites must pass the same filter as the read view, or be
  shapeless like the other failure paths.
- F-P2b: the structural probe is the only telling instrument; our live-race numbers (45 vs 0)
  are the same argument as kvnloo's rows, produced independently.
- F-P3: the counter's three-state read is prototyped; the instrument's shape is confirmed (the
  child's E1 already stages it).

## The harness findings (each one a receipt, not a retry)

- The seam's transitive closure: the utils seam needed SIX more verbatim callees
  (atomic_replace, mkstemp_beside, _mode_for_write, fsync_directory, _publish_path,
  _preserve_file_mode, _restore_file_metadata, _preserve_file_owner, default_new_file_mode,
  _is_contended_windows_replace_error) — the seam must close the FULL transitive call graph in
  one AST pass, never one callee per run (the whack-a-mole class).
- The sys.path realm contamination: running the bundle and the install in ONE process mixes
  their tools packages (the S3/S4 "installed" runs were contaminated and are void; the clean
  reruns used a fresh process per realm).
- The batch arm's dispatch imports tools.skill_provenance — outside the bundle's seam by
  design; the batch echo's response shape must be tested on the installed runtime, not the
  bundle (documented boundary, not a gap).

## What the new instruments added (tested, candidates)

- The conditional lens's instrument shape (P1b's measurement = the conditioned view: the
  failure-shape rates conditioned on action — reads echo nothing, writes echo one thing).
- The eigen lens's formalization holds: the verbatim class's eigenvalue ~1.0 (the whole-arc
  half-life: verbatim 1.00 x5) — the falsifier formalization stands.
- The harness lens's AB: the nulled/real live-race IS the same-model-two-harnesses AB in
  miniature — one model, one artifact, one flip (the lock), one telling probe.

## Status

All results folded into the gist + chain. The E7 candidate joins the child-edit staging (the
pair's word governs). The 3oltan reply draft gains the one-line: "we ran the full suite — the
read side is sealed by shape, and your 'just past the read' leak is real: the remove
confirmation quotes the raw entry — E7 closes it."
