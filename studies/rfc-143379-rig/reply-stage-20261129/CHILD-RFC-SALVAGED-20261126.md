# THE HARDENED READ

Parent: #143379 · Cross-link: "narrow spin-off — the read-restore path only" · Lane: the regular lane, open source first — the same lane any contributor would use.

@3oltan-seo, @kvnloo, and the room: the smallest read-restore, pre-registered, receipted like the thread's own work.

## The ask

Restore the read tool in the memory store. The smallest diff on the store's read path: the read tool returns; a failed read attempt logs a miss; compaction stays navigation. One small diff — not a new mechanism. The keeper row is row 3 of the pilot envelope (the lock's row, probe revision 5); the diff must include the replace retirement, not only the lock and append, and it must close the read-back seams in the same change.

## The mechanism

@3oltan-seo's field contour, comment 7192744535: a packed anchor at 96% at peak, then compaction rewrites history into a summary, then a cold topic with no read tool — the answer comes from the summary, formally confident, byte-accurate, premise possibly wrong, the miss invisible because there was no read attempt. The fabrication factory without read.

## The reproduction

@kvnloo's reproduction at 268bb091: a whole-file replace in _add_doc silently drops the first doc entry. At a9c65dc4, two adds keep both entries, because the add appends section-delimited. The 297/297 battery at round2-gate does not cover it.

## The condition

@kvnloo's condition, comment 7181202866, accepted in the thread at comment 7185328530 and verified by his own probe runs at comments 7186196454 and 7187597182: the anchor's lock held through the doc write, not just for the re-read; lock order anchor-first-then-doc; a single lock for the anchor-only and USER.md writes. His ten-trial table (comment 7181202866) settled what reasoning couldn't: the race is real, the end states are always the serial ones — no entry lost, a refused one the honest end.

## The design answer

The thread's open question (comment 7181202866: a doc as one blob, or an accumulation?) is answered here: a doc add appends, section-delimited like the anchor; the whole-file replace is retired from the write path. The append recovers the overwrite only when the replace is gone; a held anchor lock does not transmute a replace into an append. The moved-gate arm (registered at comment 7180410794) folds into this diff: the gate lives inside the anchor's lock by construction.

## The smallest diff

One small diff on the store, shaped by @kvnloo's land-and-run prescription (comment 7186196454), not a new mechanism:

- `tools/memory_tool_store.py` — `MemoryStore.read` restored (the 12-line method per #141876, as hardened by jfugalde's review: locked, stateless, sanitized) · `_add_doc`: locked re-read → append → write under the anchor's lock, the lock held until the doc write is published · the whole-file replace retired from the write path (C4 from the condition matrix, accepted as written; C5: the no-gate-fixes-it class — CONDITION-MATRIX-NOTES.md §C.4).
- `tools/memory_tool.py` + `tools/write_gate.py` — the read-back seams close in the same change (xngg1021's fault-injection simulations, comment 6630249660; jfugalde's measured seam, comment 6399028865): the batch-path `verify_post_write` returns `readback_failed`, not success; the single-op add/remove/patch blind spots (write_gate.py:672-673, :680-685, :687-691) are fixed; `closest_entries` stops handing the BLOCKED text back on both paths.
- One regression test with real fcntl — two adds keep both entries; a removal racing an add ends in the serial state.

## The evidence stack

- Probes at exact heads, comment 7087999804: MAIN read → Unknown action 'read' (409 pass); #116673 at 60a2e156 red, own 16/16; + b6ff7dae green 17/17; MAIN + #116673 + #141876 at ec649ad9 green — 443 pass, dispatch contract 64/64; round2-gate at 268bb091 red 297/297.
- The read-back seams, xngg1021, comment 6630249660: fault-injection simulations across the pinned heads — the batch-path bypass (`memory_tool.py:331-369`, a batch op whose disk write dies returns success while the disk holds the pre-edit entry); the single-op blind spots (`write_gate.py:672-673`, :680-685, :687-691); `closest_entries` handing the BLOCKED text back on both paths (jfugalde's measured seam, comment 6399028865).
- The compressor's decay mechanics, code-grounded, xngg1021, comment 6412944809: `_augment_summary_lean` at the 300-cycle cut harvests the mechanical anchor index from the current batch of turns_to_summarize, which the next cycle's rewrite overwrites — pinned anchors survive one compaction generation; position-0 residency and pinned provenance are orthogonal.
- The compaction curve, @kvnloo's field data, comment 7106956922: owner messages surviving ~95% → 60% → 40% → 20–50% across four compactions; each summary written from the previous one; `_build_verbatim_user_section` covers only the region compacted this time. Published corroboration: the Compaction Cliff (arXiv 2608.22752), safety rules 53% → 10% after five compactions.
- The lock-receipt arm, @kvnloo, comment 7187597182: the reader holds `_file_lock` across the snapshot and the cache write, 0/100 rollbacks with real fcntl and 100/100 with the lock nulled. Adopted: probe rev 5 (`eff109fb2ba313c9713b7fc13fa585f65c9ccd79221a80e34febbefc5dd935d7`); three cold confirmations, receipt `3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9` unmoved — the unchanged bytes certify the lock inside row 3. The envelope is a row-semantics map, not a pass/fail list: row 1 measures the missing cache write, not the lock; row 3 is the lock's row; row 4 is the falsifier.

## The family

GHSA-p22p-9ph6-gmrh / CVE-2026-130164 (published Nov 19, fixed in 0.23.2, high severity): the terminal-backend file read accepting unvalidated input at a boundary. Stated as resemblance, not identity; the repo's own security page makes the OS the load-bearing boundary, with in-process pieces only heuristics. Offered as shared hazard, never as leverage.

## The pre-registration

- Falsifier (@3oltan-seo, comments 6362735198, 6369077436, 6376772075): cold-detail survival at 90%+ memory — a turn touching a referenced topic gets the detail in-context, no add being refused.
- Discriminator (@3oltan-seo, comments 6369077436, 6376772075): the miss-rate trend — misses rise when read is absent and fall when read is restored, on the record, in the open. Not the absolute zero: a single cold-pointer miss is a logged signal, not a failure.
- Gate certification (@3oltan-seo, comment 7155126154): the gate stays a survival criterion — and nothing in this thread certifies it yet. The ≥0pp at 300+ cycles, measured at 4×–8× across the whole run, clears only when a real run shows it; the phase-1 kit and the read envelope do not touch it, and our own arms stay disqualified until the probe's scope bug is repaired. The gate is the phase-2 crossing itself, and the crossing has not happened.
- The read envelope at scale (a separate instrument from the gate; the lock's determinism): 300 fresh runs per row, rows one to three 0/300, the fourth 300/300, receipt `fbefb4ac…e16`; the prediction (`08103259…`) was committed before the first run; one wording difference on the record — the receipt's bar line carries a phrase from the design document, so the bytes differ from the prediction while the results match it exactly. That bar line is design-document language, not a gate claim.
- The gate arm, phase 2 (300+ cycles / 4×–8× whole-run): ships cold, one command, a predicted receipt and sha256 — @3oltan-seo's wish, registered as written (comment 7192744535). The first certifying run comes after the probe's scope bug is fixed, per the protocol's own first step — no certifying run on the old probe. Sized against the thread's own measurements (xngg1021, comment 6401350441: the hot-tier 2,200 / 1,375 covering 35% of facts / 22.2% of preferences; the 3,750–5,000 / 2,350–3,000 alternative, #5320's 5,024 runs).
- Hold-back clause (@kvnloo's FB-2 pre-registration, comment 7135900146): one hold-back class, withheld by clause — its signature deliberately not written where a runner can read it, so a hint from the sequential case cannot satisfy it on its own.

## The record

- Pins: 0f602c5f (MAIN read-less baseline), 268bb091 (round2-gate, the two-add class's home), a9c65dc4 (combined fix), 60a2e156 (#116673), ec649ad9 (#141876).
- Thread: the RFC thread's full 64 comments, verbatim — 64/64, including 7192744535, 7186196454, 7187597182, 7186351716, 7185328530.
- Starting child sha256: the audited draft's hash was 867cf9ef2b0a47245f2d5cbe84863e6c7a1e32cef4298c66772e9a9fdbfbcf3f; this revision's content hash is c3db4c585445e1ba8213964806640664d56d6ce05d9af14c356e9f58783e6ae3 (logged in the staging notes, 2026-11-26).

## Open questions

- Merged-first experiment or a narrower first slice — one ask, decided by triage.
- The child-RFC's naming and its lane placement.
- The diff's regression spec against the two-writer rule's stopping points (comment 7155449141, "where the rule stops") — a check the thread can run.
- The triage ask — what moves the hardened read's restore; what causes a session to answer from its summary instead of the record.

## The close

"One ask, in one breath: what would move the hardened read's restore at triage? If the shape is wrong — a merged-first experiment, a narrower first slice, more evidence — name it, and it is our next job. Thank you for the room, and for the patience this thread has shown it."

*Pilot receipt: ENVELOPE GREEN·GREEN·GREEN·RED CONFIRMED; RECEIPT_SHA256 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9 (three cold confirmations, unmoved).*

*Prepared with Hermes and reviewed by @c0wb0yp0tat0 before posting.*
