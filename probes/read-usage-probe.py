#!/usr/bin/env python3
"""read-usage — does the agent call read, and does it use what comes back?

The store instrument answers "did the store tell the truth". This answers the next question, which
the RFC keeps separate on purpose: a green store receipt says nothing about whether anyone listened.

Two measurements, from a transcript of an agent session:

  COUNTER         how often read is called at all, per turn and per write
  COUNTERFACTUAL  when read returned entries, did the following turns use them: quoted text from a
                  returned entry, or a mutation whose old_text matches one. A read that is never
                  followed by either is a read that changed nothing.

Input is JSONL, one turn per line. Each line needs whatever it has; the probe uses what is present:

  {"role": "assistant", "tool": "memory", "args": {"action": "read", "target": "memory"}}
  {"role": "tool", "name": "memory", "result": {"success": true, "entries": ["...", "..."]}}
  {"role": "assistant", "tool": "memory", "args": {"action": "replace", "old_text": "..."}}

    python3 probes/read-usage-probe.py --file session.jsonl
    python3 probes/read-usage-probe.py --file a.jsonl --file b.jsonl --json

Exit codes: 0 measured, 2 unreadable, 3 no turns found.

What it cannot see is stated rather than implied: if the transcript has no tool results, the
counterfactual is unscored, not zero. An unmeasured thing reported as zero is the defect this lab
exists to avoid.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

READ_ACTIONS = {"read"}
WRITE_ACTIONS = {"add", "replace", "remove", "patch"}


def load(paths):
    turns = []
    for p in paths:
        for line in Path(p).read_text(encoding="utf-8", errors="replace").splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                turns.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return turns


def entries_of(turn):
    """The entries a tool result returned, if it returned any."""
    res = turn.get("result")
    if isinstance(res, dict):
        for key in ("entries", "memory_entries", "user_entries"):
            val = res.get(key)
            if isinstance(val, list) and all(isinstance(x, str) for x in val):
                return val
    return None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", action="append", default=[])
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    if not a.file:
        ap.error("--file is required (one or more JSONL transcripts)")

    turns = load(a.file)
    if not turns:
        print("RESULT: NO TURNS — the transcript is empty or unreadable", file=sys.stderr)
        return 3

    read_turns, used_turns = [], []
    reads = writes = 0
    reads_returning_entries = 0
    used = unused = 0
    unscored = 0

    for i, t in enumerate(turns):
        args = t.get("args") or {}
        action = str(args.get("action", "")).lower()
        if action in READ_ACTIONS:
            reads += 1
            read_turns.append(i)
            # look ahead for the result and then for any use of it
            entries, j = None, i + 1
            while j < len(turns) and entries is None and j <= i + 3:
                entries = entries_of(turns[j])
                j += 1
            if entries is None:
                unscored += 1
                continue
            reads_returning_entries += 1
            window = turns[j:j + 4]
            needle_used = False
            for nxt in window:
                nargs = nxt.get("args") or {}
                naction = str(nargs.get("action", "")).lower()
                if naction in WRITE_ACTIONS and nargs.get("old_text"):
                    if any(nargs["old_text"] in e for e in entries):
                        needle_used = True
                        break
                blob = json.dumps(nxt, ensure_ascii=False)
                if any(len(e) >= 12 and e[:24] in blob for e in entries):
                    needle_used = True
                    break
            if needle_used:
                used_turns.append(i)
            used += 1 if needle_used else 0
            unused += 0 if needle_used else 1
        elif action in WRITE_ACTIONS:
            writes += 1

    scored = used + unused
    report = {
        "turns": len(turns),
        "read_calls": reads,
        "write_calls": writes,
        "reads_per_write": round(reads / writes, 3) if writes else None,
        "reads_with_results": reads_returning_entries,
        "used_after_read": used,
        "unused_after_read": unused,
        "unscored_reads": unscored,
        "use_rate": round(used / scored, 3) if scored else None,
        "read_turn_indices": read_turns,
        "used_turn_indices": used_turns,
        "replay": f"python3 probes/read-usage-probe.py --file {' '.join(a.file)}",
        "receipt": hashlib.sha256(
            json.dumps([reads, writes, used, unused, unscored], sort_keys=True).encode()
        ).hexdigest()[:16],
    }
    if a.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"turns={len(turns)} reads={reads} writes={writes} "
              f"reads_per_write={report['reads_per_write']}")
        print(f"reads_with_results={reads_returning_entries} used={used} unused={unused} "
              f"unscored={unscored} use_rate={report['use_rate']}")
        print(f"RECEIPT {report['receipt']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
