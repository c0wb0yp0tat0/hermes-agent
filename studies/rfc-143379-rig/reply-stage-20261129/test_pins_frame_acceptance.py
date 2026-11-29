"""The FRAME-PIN enrichment — the operator's concept tested against kvnloo's /pin mechanism.

The concept: /pin can pin a CONCEPTUAL FRAME, not just a method's state — the ground a
set of receipts is read under ("potato, potato, potato — same root, different ground").
The hypothesis under test: the frame needs NO new mechanism — it is already a pin whose
contradictions are enforced — and a frame change is a NEW pin, never silent drift.

Rows:
  F1. A frame line pinned survives 4 compactions verbatim (same envelope as C1).
  F2. A summary contradicting the frame is flagged (the row-4 check, applied to a frame).
  F3. A frame change is a new pin, never a silent edit: both versions carried; a summary
      contradicting EITHER version is flagged (named, never silent).
  F4. The basic step-away test: the work's state pinned once, one compaction, byte-verbatim.
"""

from __future__ import annotations

import pytest

from tests.agent.test_pins_acceptance import (
    _agent, _compact, _lossy_summarizer, _pin, _seed_round, _store, _summary,
)
from tests.fixtures.storage_seed import seed_session

FRAME = "<frame: read-restore-phase-1 · the mechanism potato> every receipt lands on this ground."
FRAME_V2 = "<frame: read-restore-phase-2 · the bounded read> the ground moves by a new pin."
STATE_LINE = "The staged reply sits in the drop stage, waiting the pair's word; nothing posts without it."


# -- F1 ---------------------------------------------------------------------------------------------

@pytest.mark.parametrize("in_place", [True, False])
def test_F1_frame_line_survives_four_compactions_verbatim(tmp_path, in_place):
    store = _store(tmp_path)
    try:
        seed_session(store, "f1", "cli")
        _seed_round(store, "f1", 0)
        assert _pin(store, "f1", FRAME)
        agent = _agent(store, "f1", in_place, lambda: "Worked on the files.")
        survived = []
        for round_no in range(1, 5):
            summary = _summary(_compact(agent, store))
            survived.append(FRAME in summary)
            _seed_round(store, agent.session_id, round_no)
        assert survived == [True] * 4, f"frame verbatim per compaction: {survived}"
    finally:
        store.close()


# -- F2 ---------------------------------------------------------------------------------------------

def test_F2_summary_contradicting_the_frame_is_flagged(tmp_path):
    store = _store(tmp_path)
    try:
        seed_session(store, "f2", "cli")
        _seed_round(store, "f2", 0)
        assert _pin(store, "f2", "The first phase is the read restore.")
        agent = _agent(store, "f2", True, lambda: "The first phase is not the read restore; the pilot is phase two.")
        summary = _summary(_compact(agent, store))
        assert "Possible contradiction with pin 1" in summary
        assert bool(getattr(agent, "_pin_contradictions", [])) is True
        assert "1. The first phase is the read restore." in summary  # the frame is still carried verbatim
    finally:
        store.close()


# -- F3 ---------------------------------------------------------------------------------------------

def test_F3_frame_change_is_a_new_pin_never_a_silent_edit(tmp_path):
    from agent import pins
    store = _store(tmp_path)
    try:
        seed_session(store, "f3", "cli")
        _seed_round(store, "f3", 0)
        assert _pin(store, "f3", FRAME)
        assert _pin(store, "f3", FRAME_V2) is True  # the frame moves by a new pin
        assert len(pins.list_pins(store.sessions, "f3")) == 2  # both versions pinned, none evicted
        # a summary contradicting the CURRENT frame version is flagged
        agent = _agent(store, "f3", True, lambda: "The bounded read comes first; phase one is not the read restore.")
        summary = _summary(_compact(agent, store))
        assert "Possible contradiction with pin 1" in summary or "Possible contradiction with pin 2" in summary
        # neither version was evicted by the change: both still verbatim in the summary
        assert FRAME in summary and FRAME_V2 in summary
    finally:
        store.close()


# -- F4 ---------------------------------------------------------------------------------------------

def test_F4_basic_step_away_roundtrip(tmp_path):
    store = _store(tmp_path)
    try:
        seed_session(store, "f4", "cli")
        _seed_round(store, "f4", 0)
        assert _pin(store, "f4", STATE_LINE)
        # step away: one compaction happens while we are gone
        agent = _agent(store, "f4", True, lambda: "Worked on the files.")
        summary = _summary(_compact(agent, store))
        # step back: the pin is byte-verbatim where we left it
        assert STATE_LINE in summary
        assert summary.count(STATE_LINE) == 1
        assert isinstance(agent._pin_contradictions, list) and not agent._pin_contradictions
    finally:
        store.close()
