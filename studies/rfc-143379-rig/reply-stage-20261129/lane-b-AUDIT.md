# LANE B AUDIT — REPLY-DRAFT.md vs RECORD.md (RFC #143379)

Audit date: 2026-11-25. Artifact: REPLY-DRAFT.md. Ground: RECORD.md (compact ground pack).
Nothing public — no posts, no pushes, no writes outside this run's own files.

## Method
Line-by-line: every pin, row ID, byte count, arm name, quote, date, and mechanism description
in the draft was traced to RECORD.md. The register contract (row 6-13) and the wall clause
(rows 40-41) govern: receipts over claims; one truth per row; thank-you first, ask-back last;
no gate-talk; no invented praise. A claim not traceable to RECORD.md is marked FINDING
(UNVERIFIED) with citation — never silently fixed, never guessed around.

## Findings (draft quote | verdict | severity | citation | suggested fix)

### F1 — kvnloo §, para 2: "The rule is the fix's first arm, now with upstream provenance."
- Verdict: FINDING
- Severity: LOW
- Citation: RECORD.md row 32: "The fix's three arms: `_file_lock`, `_sanitize_entry`, hardened `def read`";
  draft's own next sentence ("Where the rule stops is where the fix's other arms live") implies the rule
  spans beyond the first arm.
- Fix: reword to tie the rule to the lock arm specifically, e.g. "the rule is embodied in the fix's
  lock arm (`_file_lock`)"; the two-writer rule is kvnloo's mechanism, not the full three-arm fix.

### F2 — kvnloo §, para 2: "the stall-on-read arm stays green at every single-arm row and turns red only
  at the both-removed row (your table: lock without cache write — green; both removed — red)."
- Verdict: FINDING
- Severity: MED
- Citation: RECORD.md row 21: stall-on-read pre-registered green/green/green/red with the RED at
  no-lock+cache (pin 60a2e156); row 29: "60a2e156 — #116673's head (native read rolls back: no-lock+cache
  RED 0/10)"; row 19: "both-removed-turns-red is OUR claim from 11-23, not yours". The "both removed —
  red" row is the author's own 11-23 claim, not kvnloo's table; the stall-on-read red row is
  no-lock+cache, not "both removed".
- Fix: "the stall-on-read arm is green/green/green/red with the red at no-lock+cache (60a2e156)"; drop
  the "(your table: lock without cache write — green; both removed — red)" parenthetical, which cites
  the wrong table and misstates the red row.

### F3 — kvnloo §, para 2: "'yes, it breaks — and the arm is pre-registered as you offered.'"
- Verdict: FINDING
- Severity: MED
- Citation: RECORD.md row 23: kvnloo's row asks "does it break at the anchor gate ...?" and never asserts
  the break as fact; the record contains the question and the offer to run the moved-gate arm, not a
  finding that it breaks.
- Fix: mark the claim accordingly — "the hypothesis is that it breaks — and the arm is pre-registered as
  you offered" — or "the record does not yet settle this; the arm is pre-registered".

### F4 — kvnloo §, para 1: "tested as shipped, never described from memory."
- Verdict: FINDING
- Severity: LOW
- Citation: RECORD.md rows 13/41: register contract demands receipts over claims and the wall clause
  marks untraceable claims UNVERIFIED; no record line supports the meta-claim about how the reply was
  composed.
- Fix: remove, or soften to "grounded in the exchange above rather than from memory".

### F5 — kvnloo §, para 3: "The hold-back class stays held and unnamed by clause, unchanged."
- Verdict: FINDING
- Severity: LOW
- Citation: RECORD.md row 16: "the hold-back class withheld by clause".
- Fix: drop "held and unnamed" — record says "withheld by clause".

## Verified as OK (verbatim matches where cited)
- kvnloo § "Locked re-read → mutate → write under a sidecar _file_lock, temp-file + fsync + os.replace,
  changes applied to the entries read from disk and never the old in-memory list" — matches kvnloo's
  row 7155449141 (arms, sidecar, fsync, os.replace, disk entries).
- kvnloo § "at a9c65dc4 the chain-doc anchor gate (memory_tool_store.py#L485-L489) runs before the
  target lock" — matches row 23 verbatim (gate L485-L489 before target lock).
- "Run it at a9c65dc4, a39b00bf and 268bb091" — all three pins are in RECORD.md rows 26-30.
- kvnloo § "the same live-list surface our reader arm goes red on; ... next locked re-read" — matches
  row 23.
- 3oltan § pace/gate/evidence-boundary accepted as named — rows 22 and 36-37 addressed.
- 3oltan § "nothing in this thread certifies it" — consistent inference (row 22: numbers all over the
  line; arms disqualified until scope-bug repair); paraphrase, not verbatim.
- 3oltan § "the first pre-registered arm for the restored read gets pointed at you to run" — matches
  row 22 "point it at me and I'll run it".
- Sign-off "Prepared with Hermes and reviewed by c0wb0yp0tat0 before posting." — register row 12 exact.
- The two-writer fold question-back ("...we would borrow that rule gladly") — row 21 verbatim.
- "one add, one concurrent reference-removal, receipt by bytes" — new arm proposal, consistent with the
  record's pin list and with the register's receipts-over-claims stance.

## Objective-lens line
- kvnloo: anchor-gate question answered (as hypothesis + pre-registered arm, pending his naming of the
  gate's lock placement), his offer accepted, absorbed rule mapped to the fix, question-back present — no
  dangling item except the second pre-registration row, which awaits kvnloo's naming (record row 38).
- 3oltan: all three asks (pace/gate/evidence boundary) answered as named, trailing promise + pointer at
  him to run the first restored-read arm — nothing dangling.
- Outstanding (record row 38, owed, not claimed): restored-read arm pointed at 3oltan once runnable; the
  two staged reads (#137650, #116788) — "not run, not claimed".
