# READ KIT — APPLIED TO THIS SESSION (2026-11-28, pve1 · Telegram gateway)

Origin: the operator's ask — anchor to MEMORY.md + the chain INDEX + USER.md, find the read kit
from the RFC (#143379), and make sure it is applied to THIS session the way the session right
before this one had it (that session's record: FINDINGS-PILOT-KIT-ON-OUR-LAYER-20261127.md).
Discovery-log shape; MAP rows asserted → status → basis; receipts byte-verified where the
discipline applies. Nothing posted; the word gate untouched.

## Verdict, one line

The read kit is applied and GREEN on this session: the RFC's phase-1 pilot kit reproduces its
published envelope and hash byte-for-byte, the standardized 12-cell battery runs green on pve1
from this session, and the installed store's `read()` answers both anchors live (11 memory + 13
user entries, twice-read identical, file hashes unchanged) — with the same named surface gap as
before (this session's memory tool exposes add/patch/remove only, so read-invoked = 0 by
construction on the agent path; the store layer is verified).

## MAP matrix

| # | Asserted | Status | Basis (byte-verified) |
|---|---|---|---|
| K1 | The RFC's phase-1 pilot kit reproduces its published envelope | PASS | `sh RUN.sh` (cold copy in scratch): GREEN · GREEN · GREEN · RED — `ENVELOPE: GREEN-GREEN-GREEN-RED CONFIRMED`; `RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9` (matches the reference receipt on our machine, 2026-11-25). |
| K2 | The standardized hybrid battery runs green on pve1 from this session | PASS | `hybrid_battery.py` vs the bundled fixed store (`a43818a6…1586a` = #141876 head 6609dac): sanitized view (BLOCKED marker, blocked index [1], no threat-text leak), twice-read identical, hash unchanged, dispatch `success`, user-read 2 entries, empty read ok, corrupt read refused with nothing changed, structural 50/50 inside + 50/50 outside, live-held 21/80 (scheduling-dependent; cited by run). |
| K3 | The installed store's read answers both anchors live | PASS | Installed Hermes v0.23.1 (local `3b4215785882`, store sha256 `260897d6…8eb34`): `read('memory')` → 11 entries, `read('user')` → 13 entries; messages "Read MEMORY.md (11 entries)." / "Read USER.md (13 entries)." Counters reflect the loaded cache: cold-process direct read reports `entry_count 0` / `usage 0%` while `read_entries` carries all 11; after `load_from_disk()` it reads 11 / 97% — 2,147/2,200 (memory) and 13 / 97% — 1,346/1,375 (user). Hashes unchanged throughout. |
| K4 | The read is stateless | PASS | MEMORY.md sha256 `07023b4c…c4cc` and USER.md sha256 `672d930d…4f46` identical before and after both reads; twice-read JSON byte-identical for each target. |
| K5 | This session's tool surface still lacks the read action | CONFIRMED | The session's `memory` tool schema = operations add / patch / remove only → read-invoked = 0 by construction. Installed `memory_tool.py` registers the read action (`"read"` at L119; schema enums L412 + L446) — the wiring exists in the runtime, not on this surface. |
| K6 | The installed read is kvnloo's spec-2 shape (stateless, no read-side lock) | CONFIRMED | `read()` body at store L441-455 calls `_read_raw_checked` bare; `_file_lock` only at L257 (def) and L350 (inside `_mutate`) — atomic temp+rename is the safety. |

## The runs (receipts)

1. **Phase-1 pilot kit** (the RFC-facing kit 3oltan ran; `PILOT-KIT-PHASE1/`, copied cold to
   scratch so the staged receipt.json is untouched):
   `as-at-pin: GREEN · lock-removed: GREEN · cache-write-restored: GREEN · both-removed: RED
   → ENVELOPE: GREEN-GREEN-GREEN-RED CONFIRMED · sha256 3ff6aee4…fba9`.
   Note (state honesty): this disk copy is the pre-revision-5 kit. The record's revision 5
   (kvnloo's lock-holding reader arm) replaces row 3 and moves the four-row hash (receipt
   `fbefb4ac…e16`, prediction `08103259…`); the published four-row kit remains this RFC-facing
   version, and row 3's known 2% flake did not fire on this run.
2. **Standardized hybrid battery** (artifact `a43818a6…1586a`; scratch bundle):
   one JSON receipt, pve1 / fcntl / Python 3.13.5 — all K2 cells green:
   `{"backend":"fcntl","host":"pve","artifact":"a43818a6…1586a","blocked_marked":true,
   "threat_text_leaked":false,"twice_read_identical":true,"hash_unchanged":true,
   "dispatch_ok":true,"user_read_entries":2,"empty_read_ok":true,"corrupt_read_refused":true,
   "corrupt_nothing_changed":true,"inside_blocked_50":50,"outside_acquired_50":50,
   "blocked_during_live_read":21}`.
3. **Live anchor read** (installed store, this session): `read('memory')` 11 entries +
   `read('user')` 13 entries, two passes each, byte-identical; file hashes unchanged.

## State note (found during the find)

The study clone's standardized copy (`studies/rfc-143379-rig/read-battery-20261127/readkit-bundle/`)
is currently degraded to `__pycache__` only — the `.py` sources are gone from the working tree
(the untracked-path vanish class this clone is known for; `git ls-files` shows 0 tracked files
under it). The runnable copy is the scratch bundle at `/root/.hermes/cache/scratch/readkit-bundle`
(store sha `a43818a6…1586a`). The durable homes for the kit remain the served tree + the gist,
not the contested clone's working tree.

## Reproducibility

- Phase-1 kit: copy `PILOT-KIT-PHASE1/` cold → `sh RUN.sh` (needs the study clone at
  `a9c65dc4`, or the shipped `memory_tool_store.py` fallback in the kit dir).
- Hybrid battery: `python3 hybrid_battery.py <bundle-root>` where the bundle root holds
  `tools/memory_tool_store.py` at `a43818a6…1586a`.
- Live read: `python3` + `sys.path.insert(0, '/usr/local/lib/hermes-agent')`;
  `MemoryStore().read('memory', None, 'read')` / `read('user', None, 'read')`; sha256 the two
  memory files before/after.

## Fold notes

- Measured nuance (not a defect): in a cold process the read's `entry_count`/`usage` derive from
  the live cache and read 0 / 0% while `read_entries` carries the entries; after
  `load_from_disk()` they match (11 @ 97% / 13 @ 97%). Recorded so a later reader does not
  misread the cold numbers.
- Same surface gap as the prior session's F5 — unchanged, and now re-measured on a fresh session
  and a different model: read-invoked = 0 on the agent path by construction.
- Nothing public written; the pending public-write queue is unchanged (prediction commit + reply
  rows + child edits E1-E7 + room-ask/kit offer, all word-gated).
