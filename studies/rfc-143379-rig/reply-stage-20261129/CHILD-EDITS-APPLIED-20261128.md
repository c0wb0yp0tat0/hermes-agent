# CHILD EDITS APPLIED — the proposed child gist (2026-11-28, the operator's word)

Action: the seven staged edits (E1–E7) applied to the proposed child gist so the room sees the
current table. The reply comment remains unposted (the operator's instruction: do not post the
reply yet). The child gist is the public proposal already linked on the thread; this revision is
the child's content update, not a new thread post.

## The artifact

- Gist: https://gist.github.com/c0wb0yp0tat0/577535cda874a7fc483ff9c69d5d6c86 · file
  `child-rfc-audited.md` · updated 2026-11-28T06:06:59Z.
- Before: 7,913 B · sha256 `6ed9c2d9f1ed…da10` (saved at `child-edits/child-rfc-BEFORE-20261128.md`).
- After: 10,812 B · sha256 `e4dfbee765fb…d772` (saved at `child-edits/child-rfc-AFTER-20261128.md`).
- The diff contains only the intended edits plus the revision note; no other line changed.

## What the room now sees

- *Revision 2026-11-28* note at the top — the change list, so the table is legible.
- E1: the read-invoked counter beside read-failed; the three states (restored / broken / not
  called); the prototype (six reads, invoked 6, failed 0).
- E2: the structural flock check extended to the `msvcrt.locking` path (native Windows Python
  3.14.7 — the real backend, not a stub).
- E3: the anchor-first read rule in the parked list — the anchor's lock covers everything the
  response derives from the anchor; the 50/50/0 bar; #141876 has no `chain_docs`.
- E4: the Open Questions resolved — narrower first slice, read-restore as the minimal diff, no
  merged-first; the naming/lane question remains.
- E5: the 6609dac rows added to the correctness envelope (0/1,028 + 0/6,566; 50/50 + 50/50;
  refused 50/50 vs acquired 50/50; file sha `a43818a6…1586a`), with the honest condition: the
  run is unregistered until the prediction commits and the cold re-run posts its hash.
- E6: the #12831 rationale answered — the prompt is a frozen snapshot; the read is the on-demand
  path when a cold topic's detail has been pushed out.
- E7: the remove-success echo — the one live site, reproduced; the confirmation quotes the
  sanitized marker or omits the entry text; the batch echo's dispatch import is an
  installed-runtime boundary.

## The word gate

The child edit applied on the operator's word ("we go ahead and apply suggested edits to the
proposed child gist..."). The reply comment was NOT posted ("Don't post reply yet") — it remains
staged in its one-file gist, updated to say the child's revision has landed.

## Verification

- Gist content hash matches the AFTER file (sha256 `e4dfbee765fb…d772`), one file, updated_at
  2026-11-28T06:06:59Z.
- Markers present: read-invoked, msvcrt.locking, anchor-first read rule, 6609dac, #12831,
  remove-success confirmation, Revision 2026-11-28.
- The E5 condition is stated; no claim that the cold run happened.
