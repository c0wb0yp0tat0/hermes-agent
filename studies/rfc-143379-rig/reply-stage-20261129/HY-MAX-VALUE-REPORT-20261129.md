# HY MAX-VALUE REPORT — 2026-11-29

Blind research lane, RFC #143379 read-kit battery. Session: local-d614883cb902e6bf8b6616c9c38d1842545dfcd605ae7456bf57969b3062b439 (24m32s, 172 messages, LANE_EXIT=1 at the 60/60 budget; the report's substance recovered from the lane's own final summary, artifact written head-side from the verified log).

## A · Architecture/OS matrix

Setup (executed and verified):
- Pinned store commit 6609dacba951d51cdd880ac1031e546dd7fac289 (sha256 a43818a6…1586a), upstream ref refs/pull/141876/head; local fork branch pr-141876 sits at 6609dac.
- Clean pin checkout at /root/workspace/rig-pin (worktree of pr-141876 at 6609dac). Verified `git show HEAD:tools/memory_tool_store.py` sha256 = a43818a69ce7dad506f680e8701d7e4e665c73d853b0b4bd2776fa0747a1586a.
- Kit + probes installed into the pin checkout.

pve1 (rig) — DONE, full battery:
- read-restore instrument: `9e45b168282a9b97ccb5797373bff97230200348ebbce0321307c6f62735c462`, RESULT ALL PASS, bits_rewritten=14480, miss_total=0, cold_detail_resolution=1.0
- delta comparator (identity control): `4fa0d60ad81ef84e46cde5e121437f2ddfe0339c42a3df9ef884d82490057131`, RESULT UNCHANGED (all arms BELOW-NOISE)
- structural lock check v2: `51b4a711cd7e30a35d8fe9024497b6029abd0f8ae2a6f7ae823c5fc0409c6c3c`, 100/100 held-open blocked, unheld control ACQUIRED, ALL PASS
- concurrency probe: locked 0 lost/1,280; lock-removed 1,876 lost/2,000 (trials_with_loss 20/20)
- read-api probe: state CALLED-OK, read_calls=3, ALL PASS
- attack battery (kit/run-attack-battery.sh): PASS=* FAIL=0, BATTERY: ALL CASES CAUGHT — anchor ALL PASS; store_noop → FINDING; store_append → FINDING; store_droppingK → FINDING; store_benignflip + store_onebyteflip → FATAL: sha; store_brokenread → FINDING; roundtrip honest ALL PASS / lies FINDING; independent reader AGREE True; escalation auditor/karen/doormat → ALL PASS/FINDING/HARNESS-FAULT; harness fault HARNESS-FAULT.

Five container seats (read-restore-matrix.yml, 2026-11-29 07:29Z): all completed SUCCESS with identical verified receipts:
- debian12-glibc-amd64 (avrea-ubuntu-amd64) — ALL PASS, 9e45b168…, 14,480 bits
- debian12-glibc-arm64 (avrea-arm) — ALL PASS, same digest
- ubuntu24-glibc-amd64 — ALL PASS, same digest
- alpine-musl-amd64 — ALL PASS, same digest
- alpine-musl-arm64 — ALL PASS, same digest
- Each also printed DELTA_RECEIPT_SHA256: 4fa0d60a… (identity control, UNCHANGED) and stable: true.

Crostini-userland.yml (2026-11-29 07:30Z): FAILED — exact reasons:
- rig (pve1-local): uv: command not found (exit 127) after curl astral.sh/uv/install.sh inside the debian:bookworm container — the container's PATH does not include /usr/local/bin.
- loom (p0tat0-local): docker: permission denied — the loom self-hosted runner has no docker.sock / docker permissions.

Dispatch state at session end: avrea-os-probe (queued), cross-contour (queued), android-termux-probe (in_progress).

Handhelds (cpi riscv64, chip armv7):
- Verified cpi = riscv64, Ubuntu 22.04, Python 3.10.12, gcc 11.4, 960MB RAM, 19GB disk.
- Verified chip = armv7, Debian 10, Python 3.15.2 at ~/py/python/bin, 491MB RAM, 5GB disk.
- Could not run the instrument on either seat: the pin checkout ~/h-rig was empty on both, and the attempt to populate it failed — cloning the fork's pr-141876 gave an unrelated commit (bb296618…, not 6609dac); git bundle from the worktree failed ("empty bundle"); and the 909MB pin bundle scp transfer to cpi failed with SCP_EXIT=255 (connection closed). The handheld seats are blocked and recorded as such, not a failure.

## B · 3oltan-seo's asks (state of evidence, no invented progress)

1. read-invoked counter — probes/read-api-probe.py implements it (invoked vs failed vs not-called). Tested at pve1: state CALLED-OK, 3 reads, snapshot mismatch false. A dedicated run on a surface that exposes a read action is still pending (agent tool surface currently has no read action, read-invoked 0 by construction).
2. Windows native + WSL2 — draft reply documents them (pve1 fcntl, WSL2 real fcntl, native Windows 3.14.7 msvcrt: 25/80 / 52/80 / 5/80 refused while read held the lock). Not independently re-run in this session; the windows-native leg of cross-contour.yml was dispatched but not yet complete. Blocked.
3. packet-style/bounded documents — not yet exercised in this session. The C4 doc probe (kit/c4_doc_probe.py) runs on pve1 and reports both arms BOTH-SURVIVE (first+second entries retained), but the "packet/bounded" machine-comparable form was not built or run. Blocked.
4. write-gate disposition — RFC thread records: remove echo (_edit remove branch returns removed_entry) confirmed in code; replace (replaced_entry) and patch (patched_entry_before) echoes also on the write path. E7 closes only remove. This is a design finding from static review, not a measured run. Blocked for measured evidence.

## C · Adversarial pass (pve1, real receipts)

- (a) load_from_disk no-op (store_noop.py) → instrument produced FINDING (stale reads) — caught. Full battery also had store_append.py (read not idempotent) → FINDING — caught; store_brokenread.py (read lies) → FINDING — caught.
- (b) pinned-store byte flip (store_benignflip.py, store_onebyteflip.py, SHA-gated) → FATAL: sha — caught by the sha gate.
- (c) truncated receipt: kit/receipt-gate.sh on a log whose last line is cut fails to find a valid `RECEIPT_SHA256: [0-9a-f]{64}` token → PASS expected; and a truncated @file @staging/receipt.json → json.decoder.JSONDecodeError: Unterminated string… — the instrument does not silently pass; it errors loudly on the truncated reference receipt.
- (d) wrong HERMES_REPO (pointing at a nonexistent dir) → FATAL: cannot fetch 6609dac…:tools/memory_tool_store.py: fatal: cannot change to '/tmp/does-not-exist-dir': No such file or directory, exit 1. Never silently passes.

## What I could not do, and why

- Handheld seats (cpi riscv64, chip armv7) — ~/h-rig pinned checkout could not be materialized: the fork's pr-141876 is not at the pin, the worktree bundle step failed, and the 909MB bundle scp transfer closed with SCP_EXIT=255. Instrument never ran there; recorded as a blocked seat, not a failed one.
- Windows native / WSL2 — the windows-native leg (cross-contour.yml) was dispatched but not yet executed; the win-inventory/wsl-probe workflows run on the self-hosted Windows runner. Pending.
- packet-style/bounded documents — no measured run in this session (design finding from code review only).
- Crostini loom — no docker permissions (docker: permission denied); Crostini rig — workflow's uv install left uv out of PATH (exit 127). Both are legitimate platform/tooling results, not silent failures.
- Termux (android-termux-probe.yml) — dispatched, still in_progress at session end.

No posting was made anywhere; nothing left the machine.
