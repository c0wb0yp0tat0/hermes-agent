# PIN-RECEIPT-SECTION — the receipts leg of the folding reply (compose lane, 2026-11-25)

This section is a RECEIPT appendix, not a claim set. Every row below was re-run first-hand on this machine at the exact pin while composing this section; the numbers are from that execution, and the PR #1 row ids are the landed record. It inserts into FINAL-DRAFT.md (sha256 baf5f19b707914199acbde20cc82b401ef1c84239c9c2d50061d46206b5717c9) immediately before the anchor-gate question-back, so the ask stays the last thing @kvnloo reads in his part of the reply. Nothing here posts without the pair's word; the RFC upstream stays QUIET; the honesty surface is PR #1, where the step-away pin is already rowed.

---

**The /pin receipts — your acceptance suite on our machine, then the frame we built on top of it.** You gave us the mechanism; the least we owed was to run it here rather than answer from your table. At your pin `1d3048d82d76d60cba50eabc0f5602b1544ac797` (`feat/pin-on-decision-ledger`, the `/pin` commit), on this machine, with `PYTHONPATH=. python3 -m pytest tests/agent/test_pins_acceptance.py -q`, your suite came back **12 passed** — the first-hand re-run at compose time was 12 passed in 12.33s; the rowed receipt on PR #1 (comment `7176827288`, 2026-11-25T22:49:22Z) records the same 12/12 in 14.85s. Both are the same green, and the exact table is this:

| # | Condition | What the run showed |
|---|---|---|
| C1 | Every pin survives four compactions, verbatim | 2 cases (in-place and out-of-place): all three pinned constants byte-verbatim in every one of the four compactions, both cases PASSED. |
| C2 | Stated cap, plain refusal, no eviction | PASSED: the add past `MAX_PINS` raises `PinRefused` with "already have N pins" and "no pin was removed"; 60 later decision-ledger entries and a shorter summary-written pinned section evict nothing. |
| C3 | No second store — one decision-ledger row, byte-for-byte | PASSED: the table set is unchanged before and after the add; exactly one `kind='pin'` row in `decision_ledger` in the ledger's own schema; the text round-trips UTF-8 byte-identical. |
| C4 | A summary sentence contradicting a pin is flagged | PASSED both directions: the contradicting summary raises "Possible contradiction with pin 1" and sets the agent's contradiction list; the consistent summary does neither; the pin itself stays verbatim. The documented limits of the check (opposite negation with shared words flagged; paraphrase and same-polarity not) hold as written. |
| — | Slash commands add / list / patch / remove / pin-last-message | PASSED: `/pin`, `/pins`, `/unpin` resolve; add, patch, list, remove and the last-message pin all return their exact strings, including the no-such-pin case. |
| — | Non-user writes refused | 4 cases PASSED: `model`, `tool`, `plugin` and empty origin each raise `PinRefused` with "user-only" on add, patch and remove; the decision writer and the raw ledger verb refuse a `pin` row too — the only pin left is the user's own. |

That is your four rows, the commands row, and the non-user refusals row — twelve cases, no apparatus of ours beside your test file. We ran your instrument, not a lookalike.

Then the one concept we added to your mechanism, tested the same way. The frame is not a second store and not a new primitive: it is a pin whose contradictions your check already enforces — a frame line rides `/pin` as a pin, and a change of frame is a NEW pin, never a silent edit. The enrichment test (`test_pins_frame_acceptance.py`, sha256 `858559c7d373338ab8bc93aff3c5fa296ae9d1d5d0caac12b7ff3cb2691f57de`) at the same pin, `PYTHONPATH=. python3 -m pytest tests/agent/test_pins_frame_acceptance.py -q`, came back **5 passed** in 11.27s:

| Row | What it tests | Receipt |
|---|---|---|
| F1 | A frame line survives four compactions verbatim | PASSED in-place and out-of-place (2 cases), same envelope as your row 1. |
| F2 | A summary contradicting the frame is flagged | PASSED: the flag lands, the contradiction list is set, the frame is still carried verbatim. |
| F3 | A frame change is a new pin, never a silent edit | PASSED: both versions stay pinned, neither evicted; a summary contradicting either version is named. |
| F4 | The basic step-away test — pin the work once, step away through one compaction, come back | PASSED: the pinned line is byte-verbatim exactly once on return, with no contradiction raised. |

F4 is the whole trick in its smallest form: pin, step away, return, verify. That is the step-away pin we set for ourselves before this reply left the stage — `PIN-BLOCK-20261125.md` (sha256 `cca4478fed3f758500c92e79c05b52522da62d76a17f09fcc3f4be0c84c7df78`), holding the staged reply (`baf5f19b…`), the plan deck 021 (`b7dcae65…`) and the enrichment test (`858559c7…`), framed on `<frame: read-restore-phase-1 · the mechanism potato>`. It is already rowed on PR #1 at comment `7176827288`; the two receipts that sit beside it are the stall-on-read run on our machine (`7176858866`, green-green-green-red) and the cross-session carry (`7176885944`, F5/F5b green) — the answer to "can another session use pin" is yes, because the decision ledger is the carrier, not the in-memory context.

The doors stay open on both of these, named rather than implied. If the frame line turns out to be more than the pin block should carry, it parks in the seam — a frame pin is cheap to add and cheap to move, and nothing here treats it as settled architecture. And if any row of yours disagrees with ours, that is a question before it is a verdict: we construct the minimal run that separates the two readings, at the same pin, and publish the receipt beside your table. We would rather hand you a run than a claim, and we would rather learn your reading than guess it.
