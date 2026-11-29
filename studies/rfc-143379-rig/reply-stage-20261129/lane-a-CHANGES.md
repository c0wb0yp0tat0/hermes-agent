# LANE-A CHANGES — RFC #143379 reply refine (2026-11-25)

Change log for the refined draft (lane-a-REFINED-DRAFT.md). Ground: RECORD.md.
Every change: what changed / why / citation.

1. "your table" → "our table" (draft line 5)
   - Why: the green/green/green/red stall-on-read table (lock-without-cache=green; both-removed=red) is the pre-registered table at 7154275288 ("both machines' receipts hold his table's prediction (green/green/green/red)"), not kvnloo's two-writer-rule tables (add+add red, add+remove red, replace+replace red at a39b00bf/a9c65dc4).
   - Citation: RECORD.md row 21 (7154275288); row 17 (7140129275).

2. "the rollback is the record" → "the rollback is of the writer's commit" (draft line 5)
   - Why: the record's description of the stall-on-read arm is "rolls the writer's commit back because the stale snapshot loads into the live cache"; the draft's phrase was a garbled rendering.
   - Citation: RECORD.md row 19 (7143199711).

3. "the arm is pre-registered as you offered" → "the arm carries as you offered" (draft line 7)
   - Why: the gate-arm is NOT pre-registered — what the record lists as owed is "the second pre-registration row once kvnloo names the gate's lock placement". The pre-registration (7154275288) contains only the stall-on-read arm (as drawn) and the writer-side pause as arm two.
   - Citation: RECORD.md rows 21, 38.

4. "signatures fixed now" removed (draft line 7)
   - Why: theater; no such claim exists in RECORD.md. Register contract forbids theater and un-receipted claims.
   - Citation: RECORD.md (register contract).

5. "the pre-registration's second row" → "the next pre-registration's gate row" (draft line 11)
   - Why: the pre-registration's second row is the writer-side pause (arm two); the gate row does not exist yet.
   - Citation: RECORD.md rows 21, 38.

6. Line 9 rewrite — "the same list your rule never touches" removed (draft line 9)
   - Why: per kvnloo's own rule, changes go onto the just-read disk entries (the live list), so "the rule never touches" that list is wrong. The record's phrasing is "the same live-list surface our reader arm goes red on".
   - Citation: RECORD.md rows 19, 23 (7143199711; 7155449141).

7. "the first pre-registered arm for the restored read gets pointed at you to run" → "the first restored-read arm we register gets pointed at you to run" (draft line 15)
   - Why: the restored-read arm is not pre-registered yet; RECORD.md lists it as still owed "once runnable" (row 38). Overclaim removed.
   - Citation: RECORD.md row 38.

8. Sign-off line left unchanged.
   - Why: register contract mandates "Prepared with Hermes and reviewed by c0wb0yp0tat0 before posting."; the draft already matched.
   - Citation: RECORD.md contract line.

9. Line 3 ("tested as shipped, never described from memory") left unchanged.
   - Why: matches kvnloo's confirmed runs at a39b00bf (the shipped rule) — receipted in RECORD.md row 17.
   - Citation: RECORD.md row 17.

10. Line 9 "One file per lock — the fix's scope is the same single store, never a transaction across MEMORY.md and USER.md" left unchanged.
    - Why: verbatim match to RECORD.md "one file per lock (not a transaction across MEMORY.md/USER.md, no cross-profile, no cross-host)".
    - Citation: RECORD.md row 23.
