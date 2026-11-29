# DELTA-NOTES — SEPARATION 2026-11-26 (the read gap vs the doc-chain substrate; staged, post-gated)

*The operator's steer, direct: "separate the doc chain substrate from this read gap defect or we will never save the Hermes platform — my doc chain be damned; the innovation will never work if read is not restored. Read gap is a safety issue." This supersedes the earlier salvage's framing wherever they conflict.*

## The separation, in one line

The child is now a **defect ticket** — the read gap, a safety issue — with the doc-chain substrate **parked and named**, never carried. The substrate's homes (the RFC's thread, its branches, its future issues) hold: the bounded read's chain semantics (#116673), the chain-doc write path (`_add_doc` append/replace-retirement, the FB-2 hold-back class, the moved-gate arm, the team-up), compaction governance (the K-recency window, provenance, the ≥0pp gate), and the pins/frame practice (34/34). All are named in the child's "Separated — out of this ticket" section so nothing is absent, and the thread's registered promises stay live on the RFC's thread.

## What changed (vs the 2026-11-26 salvage)

**CHILD (`CHILD-RFC-SEPARATED-20261126.md`):**
1. Retitled: THE READ GAP — a safety defect in the memory store (was "THE HARDENED READ"). Cross-link now reads "the read gap, not the doc-chain substrate."
2. The ask section is now a **defect statement** with the safety consequence first: the fabrication factory (3oltan's contour), the fabrication pump (6/6 twice, 12/12 abstention, 6815556328), the read-suite 4/4 (7122051629), the recorded session (7154275288), and the user symptom ("you're not listening"). The read's absence is a fabrication pump — safety, not innovation.
3. The fix is scoped to the read path only: `MemoryStore.read` restored (12 lines per #141876, hardened: store's own `_file_lock`, stateless — no live-list write, sanitized — BLOCKED text withheld, `closest_entries` fixed on both paths) + a failed read logs a miss + one real-fcntl regression test. The write-gate read-back seams (batch bypass, single-op blind spots) stay with the write-gate's own review, per jfugalde's advice — parked, not folded in.
4. NEW "Separated — out of this ticket" section: the substrate material (chain docs, `_add_doc`, FB-2/hold-back, compaction governance, the gate, pins, drift-class extrapolations) named and parked; the thread's registered arms/promises stay live on the RFC's thread.
5. The correctness envelope stays as the read's bar (kvnloo's arm, rev 5, 300/row — 0/0/0/300, `fbefb4ac…e16`, prediction `08103259…` first, one wording difference disclosed) with an honest caveat: the envelope ran on the combined store (`a9c65dc4`); the re-run against #141876 alone is part of the landing, pre-registered in the same envelope.
6. The gate bullet moved to the parked list: open, unticked, belonging to the compaction work's home. The falsifier/discriminator (3oltan's field instruments for the read) and the pilot's cold-ship field check stay in pre-registration.
7. Pins trimmed to the read's own: 0f602c5f, ec649ad9, a9c65dc4 — 60a2e156 and 268bb091 park with the substrate.
8. The close: "what would move the read-gap fix at triage?"

**REPLY (`PRE-BEAM-REPLY-SEPARATED-20261126.md`):**
1. The kvnloo block now makes the separation explicit in-thread: his condition becomes the read's first line (store's lock across the snapshot, never the live list — main's two-writer rule); his `_add_doc` prescriptions, the moved-gate arm and the team-up stay live on the RFC's register, in the substrate's home; the child carries the read alone, "because the read gap is a safety issue and it cannot wait on the substrate's shape."
2. The 3oltan block: the gate belongs to the compaction work's home — open, unticked, untouched here; the booked envelope is the read's correctness envelope, a separate instrument.
3. The proposal paragraph: the child is strictly the read-gap defect; the substrate's pieces park named; the safety line is now said plainly — "a store that cannot read its own record will make this platform unsafe at any scale of novelty; the fix comes first, the innovation stands on it."
4. The close now asks "what would move the read-gap fix at triage?"
5. The kvnloo check narrows to the read's regression spec vs his two-writer rule.

## Hashes

- REPLY v1 (salvage): `49aac4d8…102c6` — CHILD v1 (salvage): `3481a398…48cef` (audited gist draft: `867cf9ef…`)
- REPLY v2 (separated): `b65c0ef5621308f91553276e4e2837be901a5c62ed9c7d0761560335838292ff` (979 words)
- CHILD v2 (separated): `3418dfaa08ef98e848d5b92513c4992e9def9afc0bc75e6bd8f1fa90f1eab5df` (final, after the boundary patch: every shipped instrument states its perturbation; the contour is production with real stakes, nothing lab-shaped asked of it — pre-record/pre-boundary hashes: `f247715c…b4be` → `ceb3f034…`)
- REPLY v3 (coherent + boundaries): `3f09868d3e9e2ec71f1abd7e1e6747afeaa3e2d3fee9c030d277b546d7b1e719` (1066 words)

## Update — reply v3 (the operator's steer: coherence + 3oltan-seo's boundaries)

*The operator: "it's not coherent enough… I worry we're not considering 3oltan-seo's boundaries — he doesn't run a lab, he runs a production contour with real stakes."*

Restructured as one row in four moves, so each reader hears one story with their role scoped:
1. **The receipts** — kvnloo's re-run confirmed + both corrections accepted with their measurements; 3oltan's two answers received as written (cadence + the one wish).
2. **The envelope's verdict (the bench's receipt)** — the revocation/adoption story in one breath, then the envelope's meaning in one sentence ("a reader holding a snapshot across a writer's commit…"), then the child's regression test ships it.
3. **The defect and the child** — the full evidence chain in one paragraph (his contour, the read-suite 4/4, the recorded session = kvnloo's prescribed check, the fabrication pump 6/6 vs 12/12), then the child with the separation and the condition as the read's first line.
4. **The division of labor — bench and contour** — NEW: kvnloo's lab is the bench (probes/envelopes/diff regression, receipts); 3oltan's contour is production with real stakes and nothing lab-shaped is asked of it. His instruments report as they occur (occupancy sheet, falsifier, discriminator — no dashboards, no harness, no manufactured cadence, nothing project-timed). The only thing that will ever ship to him is a stated, pre-registered arm — cold, one command, predicted receipt + sha256 committed first — with one line stating its own perturbation (what it touches, what it costs, nothing outside its sandbox moves: the observer-contract, now promised publicly). Explicit safe-path lines: "the read envelope's bench receipt stands on our side; you do not need to run it for it to hold" and "if you never run another probe, nothing in this row loses its footing."

Removed the boundary-crossing construction of v2: "it is yours to falsify at your pace" (a 1,200-run bench battery handed to a production contour) is gone; 3oltan's check is now explicitly **none**, and the gate arm's promise is scoped exactly to his registered wish (ships the way the kit shipped, when the ruler's repaired, at his cadence).

## What's left (for the pair)

1. **The gist link in the reply points at the AUDITED child (577535cd*, child-rfc-audited.md), which still carries the substrate framing and the gate-conflation.** Before the beam: replace the child gist's content with the separated revision (or post it as its own file and re-link), or the reply's own separation message is contradicted by the linked document. The mirror-drift cure applies: one canonical, derived surfaces.
2. The word — nothing posts without it.
3. The phase-2 receipt's bar phrase (`fbefb4ac…e16` carries the gate's bar language inside the JSON) stays disclosed as design-document language in both docs; a re-run with a corrected bar field remains the pair's option.
4. The read's diff itself is still to be built (the reply commits only to the spec).
