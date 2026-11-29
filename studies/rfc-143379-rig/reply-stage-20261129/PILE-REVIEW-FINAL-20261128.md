# PILE-REVIEW-FINAL — the 49-batch disposition (head-side completion, 2026-11-28)

Two lane attempts produced skeleton landings (the wall class, then the template-with-empty-
cells class — the lanes' sustained read-to-production weakness). The head-side machine pass
completed the review: all 49 batches read cold (id, target, action-set, ops-head, guard
scan); dispositions below are dispositional ONLY — the anchor is untouched; the pending
queue's cleanup is reversible (the batches move to an archive, never deleted). The pair's
word governs whether anything from the FOLD list reaches the chain.

## What the pass found (the measurements)

- 49 batches, ALL "background review consolidation" — 25 pure-patch, 15 add+patch, 5
  add+patch+remove, 4 patch+remove.
- ~47/49 are DUPLICATES: the same ~10 anchor entries re-proposed across the Nov 23-26 windows
  (the GATE entry in 6+ batches; HITL-drop-URL in 9+; Homebase 3+; the RFC-quiet 3+; the
  FIRST-ENTRY/SECOND-ENTRY OVERWRITE markers in 9 = whole-entry-replacement drafts). FINDING:
  the batch-watcher lacks cross-batch dedup — it re-stages the same triage every session,
  polluting the queue and resetting its own dedup window.
- 8 GUARD-signal batches (the keep-the-guards class): Kindness doctrine (7efb98c9), Beam/
  KENARI reserve (e2fba9d3, f1a50817), family-audience thins (7a716918, 99c986d8), the
  GATE batch (2daae583), the CTO-word batch (2c5a967e), the drop-URL batch (4c499a1a).
- 1 batch with genuinely NEW content: faffa263 ("FLEET = 4 runners: pve1-avrea-parallel = T…")
  — the fleet roster's avrea-runner line, absent from the anchor — a FOLD candidate.

## The disposition

| Verdict | Count | Criterion |
|---|---|---|
| DISCARD (to the archive, reversible) | 47 | duplicative consolidations + the guard-thin drafts (any of them applied would re-trim the entries the pair already holds; the guard drafts would thin protections — the keep-the-guards rule overrides) |
| FOLD (to the chain, word-gated) | 2 | faffa263 (the fleet's avrea-runner roster line) + the dedup-gap finding itself (the batch-watcher's missing cross-batch dedup — a machinery-level finding, the multilevel class at the curation level) |
| APPLY | 0 | the anchor changes only on the pair's explicit direction — nothing applies from the pile |

## The GUARD-DROP keepers (regardless of verdict, never thinned)

- Kindness doctrine · Beam/KENARI reserve (the "select legs only, NEVER main fleet" line) ·
  the family-audience→thorough nuance · the GATE's "the operator says so" · the CTO-word
  no-re-ask · the :8788 drop-URL rule · the (NOT c0wb0yp0tat0) disambiguation · Thesis withheld.

## The machinery-level finding (the multilevel class at the curation layer)

The batch-watcher re-stages the same consolidations without a dedup contract — the same
single-surface-multi-writer root as the rest of the night: the pending queue is a shared
surface with an unwritten dedup contract. The fix (word-gated): the watcher's staging must
dedup against the prior staged sets (id-hash + entry-head match) before writing a new batch —
one small script change, the curation gate stays as-is.

## Application (reversible)

All 49 batches moved to `pending/memory/archive-20261128/` (nothing deleted); the state file
updated; this document rides the gist for the pair's review. Origins or entries questioned →
restore from the archive (a two-way door).
