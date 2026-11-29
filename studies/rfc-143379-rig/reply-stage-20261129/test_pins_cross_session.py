"""F5 — the cross-session pin: a pin placed in one session is read by another.

The operator's next test: we don't know yet if 3oltan-seo multi-agent-orchestrates, so
the binding property is: a pin written under one agent instance survives into a NEW
instance on the same session (the restore/session-boundary path) — the ledger, not the
in-memory context, is the carrier.
"""

from __future__ import annotations

import pytest
from agent import pins
from tests.agent.test_pins_acceptance import (
    _agent, _compact, _lossy_summarizer, _pin, _seed_round, _store, _summary,
)
from tests.fixtures.storage_seed import seed_session

SESSION_A_PIN = "Session A set this ground: verify before claiming, everywhere."


def test_F5_pin_from_one_session_is_read_by_another(tmp_path):
    store = _store(tmp_path)
    try:
        seed_session(store, "s5", "cli")
        _seed_round(store, "s5", 0)

        # --- session A (the first agent instance) pins and compacts ---
        assert _pin(store, "s5", SESSION_A_PIN)
        agent_a = _agent(store, "s5", True, lambda: "Worked on the files.")
        summary_a = _summary(_compact(agent_a, store))
        assert SESSION_A_PIN in summary_a  # carried verbatim in A's own compaction

        # --- the session boundary: a NEW agent instance on the same session id ---
        _seed_round(store, "s5", 1)
        agent_b = _agent(store, "s5", True, lambda: "Worked more.")
        # the ledger is the carrier: the new instance sees the pin without A's memory
        listed = pins.list_pins(store.sessions, "s5")
        assert SESSION_A_PIN in listed  # list_pins returns the texts, verbatim
        # and its own compaction carries the pinned block verbatim
        summary_b = _summary(_compact(agent_b, store))
        assert SESSION_A_PIN in summary_b
        assert summary_b.count(SESSION_A_PIN) == 1
    finally:
        store.close()


def test_F5b_pins_survive_a_fresh_profile_handle(tmp_path):
    # the same store reopened through a fresh persistence handle = the restore path
    store = _store(tmp_path)
    try:
        from tests.fixtures.storage_seed import seed_session as seed_a
        seed_a(store, "s6", "cli")
        _seed_round(store, "s6", 0)
        assert _pin(store, "s6", "Restore-carried ground.")
        store.close()

        store2 = _store(tmp_path)  # fresh handle, same profile dir
        from agent import pins as pins2
        listed = pins2.list_pins(store2.sessions, "s6")
        assert "Restore-carried ground." in listed
    finally:
        store.close()
