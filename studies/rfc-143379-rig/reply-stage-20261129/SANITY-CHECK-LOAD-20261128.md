# SANITY CHECK — the load, through the three frameworks (2026-11-28, head-side)

Origin: the operator's ask — find the xngg framework and the private-repo framework, and sanity
check this load (the RFC review gist, 3cbfa206…) with the data-forensics, think-tank, and
Amazon-LP skills. This document is the check's record; nothing public was written.

## The frameworks (found, with one-line selection logic)

- **xngg1021's academic-research-kernel** (the handle is `xngg1021` — "Junfu Shi", created
  2016-10-10; `xngg1022` returns 404, corrected, not assumed). The kernel's lens: the
  claim-evidence graph (asserted → status → basis), evidence receipts, the decision ledger, and
  the reproducibility discipline. Loaded from `/root/workspace/repos/academic-research-kernel`
  (skills: claim-evidence-graph, decision-ledger, research-reproducibility, quantitative-paper-audit).
- **The private-repo framework** (mechanism-of-mechanisms, the private practice ground): the
  mini-spine `deconstruct → sense → choose → calibrate → probe → review → record → compose-check`
  (`workflows/minimal-run.md`), the dispatch envelope's five sections + six operating principles
  (`schemas/dispatch-envelope.md`), and the old-school Amazon LP corpus
  (`master-page/deepdive-mission-flow/OLD-SCHOOL-AMAZON-LPS.md`, 14 LPs).
- **The skills**: defect-forensics (parent-class search), investigation-documentation
  (discovery-log form), agent-work-review (consistency/accuracy review), think-tank (spine + KB),
  grounded-citations (every claim carries its receipt). Their conventions are applied below.

## Verdict, one line

The load is substantively sound — every load-bearing number I could re-run or re-fetch held —
but the review SURFACE had four integrity defects (a stale manifest, a false-green readiness
condition, a stale reply line that missed its own newest finding, and one mislabeled sweep row).
All four are corrected in this pass; the corrections are staged on the gist, nothing public.

## MAP matrix (asserted → status → basis)

| # | Checked | Status | Basis (measured this pass) |
|---|---|---|---|
| S1 | Gist ↔ drop byte parity | PASS | 30/30 files hash-identical at the API's returned bytes before edits (gh api vs local sha256). |
| S2 | The read-kit receipt's claims | PASS | Re-ran live: phase-1 kit `GREEN·GREEN·GREEN·RED`, receipt sha256 `3ff6aee4…fba9`; hybrid battery all cells green on pve1 (fcntl, py3.13.5); installed store read 11 memory + 13 user entries, twice identical, hashes unchanged (97% / 2,147-2,200 and 97% / 1,346-1,375 after load_from_disk). |
| S3 | The P1c remove-echo finding | PASS — REPRODUCED | Sandbox on the fixed store `a43818a6…1586a`: read view shows `[BLOCKED: …]`; `remove()` returns `removed_entry` carrying the raw threat text verbatim → the leak is real, exactly as 3OLTAN-TESTS-FULL claims. |
| S4 | MANIFEST-20261127's sha table | CATCH (fixed) | 8 rows; 4 now MISMATCH (kvnloo draft, CHILD-EDITS, IMPROVEMENT-MATRIX, WAVE-RECORD) — all have documented post-staging edits (E7 append, FLAG-C3 note, Round-A append, draft sharpens). Presentation defect: an 8-file run-3 snapshot sitting on a 32-file surface without a "historical" marker. Fix: new live manifest `00-SURFACE-MANIFEST-20261128.md`; old one marked historical. |
| S5 | Composition counts across docs | CATCH (fixed by the live manifest) | MANIFEST 8 · WAVE 8/8 · IMPROVEMENT-MATRIX 7/7 · REGROUP 9/9 then 10/10 (same doc) · gist 30 → 32. Each was true at its writing moment; the surface had no current composition record. The live manifest is now that record; REGROUP carries an UPDATE note. |
| S6 | CHILD-READY-IF C3 ("E1-E7 APPLIED") | CATCH (fixed) | The child gist `577535…` is unchanged since 2026-11-27T05:23:23Z and contains none of the edit markers (read-invoked / msvcrt / remove-confirmation: all absent). CHILD-EDITS itself says "staged; applied only with the pair's word." C3 was a staged-vs-applied conflation — corrected to STAGED. |
| S7 | 3OLTAN draft vs 3OLTAN-TESTS-FULL | CATCH (fixed) | The 11-28 matrix says the draft "gains the one-line" (full suite: read side sealed by shape; the remove confirmation is the one open site; E7 closes it). The staged draft did not contain it — it would have fired without its own newest receipt and framed the echo leak as merely parked. The line is now added (body text stays clean; this doc is the staging note). |
| S8 | The 49-batch pile disposition | PASS | `/root/.hermes/pending/memory/archive-20261128/` holds exactly 49 JSON batches (counted). |
| S9 | The bookkeeper ledger rows | PASS, one CATCH (fixed) | All 8 shortlist issues exist and are open (#160985, #160991, #160925, #160907, #160844, #160940, #160957, #160945). #160972 is a row in the 140-issue sweep JSON — NOT a shortlist row; RADAR-DIGEST-READ said "shortlist row", corrected. |
| S10 | The wave's commit citations | PASS | 06e5d091, ae783130, 7611e244, 18ff33d9, 867f03e3 all exist on the fork with matching messages; 6609dac is the head of `fix/restore-read-action` (PR #141876) and carries the store sha `a43818a6…1586a`. |
| S11 | Model-catalog claim (410 / 3 free) | PASS — RE-MEASURED LIVE | Nous `/v1/models` with the rig token: 410 models, exactly 3 `:free` — upstage/solar-mini4:free, tencent/hy4-flash:free, stepfun/step-3.7-flash:free. |
| S12 | Radar claim (v0.23.5 released) | PASS — RE-FETCHED | GitHub release v0.23.5, published 2026-11-28T03:20:13Z. |
| S13 | Public-post claims inside the load | PASS | No document claims a post that happened; the only "posted" is the kvnloo draft's future conditional ("hash posted on the thread"). Machine-log rows are the excepted cadence. |
| S14 | The load's own framework conformance | PASS with notes | Spine: all eight elements present across the docs (calibrate is thin — confidence/flags exist but no uniform counter-evidence column; named as a note, not a failure). Envelope five sections: present (REGROUP §4, trinity docs). Six principles: all observable. LP loop: Deliver Results (artifacts), Dive Deep (measurements), Earn Trust (self-critical registers), Insist on Standards (this pass), Are Right A Lot (C1 disconfirm honored). |
| S15 | Two model/system facts asserted in the receipt | PASS | Installed v0.23.1 local 3b4215785882; store read spec-2 shape (read body L441-455 bare; `_file_lock` only L257/L350). |

## The catches, by severity

1. **C3 false green (material, fixed).** A readiness gate claimed the child edits were applied
   when they were staged. If the pair had fired on the gate's word, the child would have shipped
   without E1-E7 while the gate said otherwise. Corrected; the child gist's unchanged revision
   is the proof.
2. **Stale 3oltan reply (material, fixed).** The reply missed the session's strongest new
   finding (the remove-echo, reproduced here) and mis-disposed of it. The measured line is now in
   the draft; the word gate still governs.
3. **Stale manifest (surface integrity, fixed).** 4/8 hashes mismatched current bytes; the
   surface had no current composition record. New live manifest; the old one is historical.
4. **Mislabeled ledger row (minor, fixed).** #160972 is in the 140-row sweep, not the 8-item
   shortlist.

## What this check does NOT cover (OWED, never faked)

- The WSL2 and native-Windows contour receipts: not re-run from this host (the docs' own
  receipts stand; the three-contour claim is their record, not re-measured here).
- The stepfun 4-hour stall: a historical event; its round logs were not re-opened.
- The lane verdicts' internal reads (solar READY, hy4 HOLDS): their artifacts are cited, not
  re-audited line-by-line here.
- The krecency 17.9% conditioned-rate correction: carried as flagged (FLAG-C3), not re-derived.
- Gist web rendering: file contents are byte-verified via the API; the rendered page was not
  screenshotted.

## Compose-check

- Every catch has a disposition and a location; every PASS has a re-runnable basis.
- The load's own laws held: failures recorded as findings, contradictions flagged not smoothed,
  nothing public written, the word gate untouched.
- Artifact: this file + `00-SURFACE-MANIFEST-20261128.md` (the live composition/hash record).
