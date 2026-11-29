"""PIN MATRIX — the cross-session property, swept over the cells that matter.

Matrix: compaction mode (in-place / out-of-place) × session-boundary type
(new agent instance on the same handle / fresh persistence handle) × pin content
shape (single line / two-line / frame line). 12 cells, all asserting: the pin is
listed verbatim by the second session AND carried verbatim in its compaction,
exactly once.

Enforcement rows (the ledger's authority crosses the boundary):
  M-cap:      the cap holds after the boundary — the 9th pin is refused by session B.
  M-contra:   a summary contradicting session A's pin is flagged in session B.
  M-origin:   a non-user write is refused by session B, the same as by A.
"""

from __future__ import annotations

import pytest

import agent.pins as pins
from tests.agent.test_pins_acceptance import (
    _agent, _compact, _lossy_summarizer, _pin, _seed_round, _store, _summary,
)
from tests.fixtures.storage_seed import seed_session

PIN_SINGLE = "Matrix ground: verify before claiming, everywhere."
PIN_MULTI = "Matrix two-line pin, first line.\nSecond line stays attached."
PIN_FRAME = "<frame: matrix-test · the ground every receipt lands on>"
CONTENTS = {"single": PIN_SINGLE, "multi": PIN_MULTI, "frame": PIN_FRAME}


@pytest.mark.parametrize("in_place", [True, False])
@pytest.mark.parametrize("boundary", ["new-instance", "fresh-handle"])
@pytest.mark.parametrize("shape", ["single", "multi", "frame"])
def test_matrix_cross_session_cells(tmp_path, in_place, boundary, shape):
    text = CONTENTS[shape]
    store = _store(tmp_path)
    try:
        seed_session(store, "m1", "cli")
        _seed_round(store, "m1", 0)
        assert _pin(store, "m1", text)

        # the boundary
        if boundary == "fresh-handle":
            store.close()
            store = _store(tmp_path)
        else:
            pass  # same handle; the new instance below is the boundary

        # session B: a new agent instance, no memory of A
        _seed_round(store, "m1", 1)
        agent_b = _agent(store, "m1", in_place, lambda: "Worked more.")
        assert text in pins.list_pins(store.sessions, "m1")
        summary = _summary(_compact(agent_b, store))
        assert text in summary
        assert summary.count(text) == 1
    finally:
        store.close()


def test_matrix_cap_holds_across_the_boundary(tmp_path):
    store = _store(tmp_path)
    try:
        seed_session(store, "m2", "cli")
        _seed_round(store, "m2", 0)
        for i in range(8):
            assert _pin(store, "m2", f"cap line {i}" if i else "cap line 0")
        agent_b = _agent(store, "m2", True, lambda: "Worked more.")  # the boundary
        with pytest.raises(pins.PinRefused):
            pins.add_pin(store.sessions, "m2", "cap line 9", origin="user")
        assert len(pins.list_pins(store.sessions, "m2")) == 8  # nothing evicted
    finally:
        store.close()


def test_matrix_contradiction_flagged_in_session_b(tmp_path):
    store = _store(tmp_path)
    try:
        seed_session(store, "m3", "cli")
        _seed_round(store, "m3", 0)
        assert _pin(store, "m3", "Phase one is the read restore.")
        agent_b = _agent(store, "m3", True, lambda: "Phase one is not the read restore.")
        summary = _summary(_compact(agent_b, store))
        assert "Possible contradiction with pin 1" in summary
    finally:
        store.close()


def test_matrix_non_user_write_refused_in_session_b(tmp_path):
    store = _store(tmp_path)
    try:
        seed_session(store, "m4", "cli")
        _seed_round(store, "m4", 0)
        assert _pin(store, "m4", "Session A's ground.")
        agent_b = _agent(store, "m4", True, lambda: "Worked more.")  # the boundary
        with pytest.raises(pins.PinRefused):
            pins.add_pin(store.sessions, "m4", "model wrote this", origin="model")
        with pytest.raises(pins.PinRefused):
            pins.add_pin(store.sessions, "m4", "tool wrote this", origin="tool")
        assert "Session A's ground." in pins.list_pins(store.sessions, "m4")
    finally:
        store.close()
