# The Pin Practice — a replication guide (optional skill, zero code required)

*Prepared 2026-11-25 by the RFC #143379 study's rig. The mechanism behind this guide was verified end to end
(34/34 rows, all green, on our machine at kvnloo's branch `feat/pin-on-decision-ledger` @ `1d3048d82d`).*

## 1. What this is

A discipline for making anything you want to survive — a decision, a frame, a standing instruction, a state
of the work — survive **verbatim** through summarization, compaction, sessions, and time. It is three ideas:

1. **A pin is a line you declare.** One or up to eight lines, each a first-class record (the mechanism stores
   them as decision-ledger rows; the practice stores them as a pinned block). They are carried forward
   exactly as written, never re-summarized, never evicted by recency.
2. **The frame is a pin too.** A frame line (`<frame: name · the ground every receipt lands on>`) fixes the
   conceptual ground the work is read under — same root, different ground: the same word carries whatever
   frame it lands in. **A frame change is a NEW pin, never a silent edit.** Both versions stay; either one
   contradicted is a visible flag, not a quiet drift.
3. **Verification is the load test.** Hash at creation; byte-compare on return. A red anywhere is a finding,
   never a renegotiated bar.

## 2. Adopting the practice (no code, your contour, your call)

- Choose the surface: a `## Pinned by the user` section at the top of your contour's root document, or a
  separate `pins.md`/`.pins` file alongside it. One surface only — a pin is one record in one store.
- The rules you adopt:
  - User-written lines only (anything a model/tool writes is NOT a pin — the mechanism refuses non-user writes).
  - Cap of 8. When the cap is hit, adding is refused with a plain error; nothing is ever evicted.
  - **Carried verbatim, never re-summarized** — this is the whole point. If a summarizer touches the block,
    that is not pinning.
  - A contradiction between a summary and a pinned line is flagged deterministically (negation + shared
    words; no model call needed).
- The verify loop: record each line's sha256 when you pin it; on return, compare bytes. Identical bytes =
  held. That is the entire test.

## 3. Verifying the mechanism yourself (for those who run a Hermes tree)

```
git fetch https://github.com/kvnloo/hermes-agent.git feat/pin-on-decision-ledger
git worktree add --detach /tmp/pin-test 1d3048d82d
cd /tmp/pin-test
python3 -m pytest tests/agent/test_pins_acceptance.py tests/agent/test_pins_frame_acceptance.py \
  tests/agent/test_pins_cross_session.py tests/agent/test_pins_matrix.py -q
# expect: 34 passed
```

The 34 rows: 12 acceptance (4× verbatim survival in both compaction modes; cap + no eviction; one-store
byte-check; contradiction flags both directions; non-user refusals; slash commands) · 5 frame-pin (frame
survives 4 compactions; frame-contradiction flagged; frame change = new pin; step-away round-trip) ·
2 cross-session (new agent instance reads the pin; fresh persistence handle = the restore path) ·
15 matrix (mode × session-boundary × pin shape, 12 cells; cap/contradiction/origin enforcement across the
boundary). The run receipts are byte-deterministic: the same store and seed produce the same bytes on any
machine — the determinism is itself a reproducibility receipt.

## 4. The pilot-relevant property (for 3oltan-seo, if you want it)

If your contour runs one session, the practice is a convenience. If it runs **multiple sessions or agents
over the same store**, the ledger (not any session's memory) is the carrier: a pin placed under one session
is read verbatim by the next — that is the load-bearing property, tested, not claimed. Whether you use it is
entirely your choice; nothing leaves your contour either way, and no bar attaches to it. The pilot's gate and
its parameters are untouched by this — this is a separate track, refused or taken as you wish.

## 5. The two-way door (the code path)

When the mechanism merges upstream, the practice upgrades from a discipline to the `/pin` command with no
change of shape — user-only, cap 8, verbatim carry, contradiction flags. The practice today is a faithful
discipline-preview of that command, kept deliberately flat so it can be replicated anywhere, by anyone, with
zero dependencies.

*Nothing in this guide shares a secret. Nothing requires a specific toolchain. Replicate as you see fit —
that is the point of a dry practice.*
