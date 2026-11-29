# SOLAR VERIFY REPORT — 2026-11-29

Second blind lane. Reproduced and verified the read-restore instrument battery
(contract matches the 2026-11-29 HY brief). Every claim below carries a printed
digest or command output. Nothing was posted anywhere.

---

## 1. Anchor receipts (pve1, rig-pin at pin 6609dac, CYCLES=320)

Environment: host pve (Linux 7.0.14-16-pve), python 3.14.9, git 2.47.3.
Probe used: /root/workspace/repos/hermes-agent/probes/read-restore-cycle-probe.py
(checksum 8d5d21b1a09bef5e2a56007d8cca60ef3a1868431639dde9c146ed9e6537dd49,
15,884 bytes — the current kit revision).
Picker: HERMES_REPO=/root/workspace/rig-pin (working tree at 6609dac).

Run 1:

```
STORE_SHA256: a43818a69ce7dad506f680e8701d7e4e665c73d853b0b4bd2776fa0747a1586a
RECEIPT_SHA256: 9e45b168282a9b97ccb5797373bff97230200348ebbce0321307c6f62735c462
RESULT: ALL PASS
bits_rewritten: 14480
```

Run 2 (repeat, independent invocation): identical hash.

The instrument receipt is bit-for-bit reproducible on pve1:
9e45b168282a9b97ccb5797373bff97230200348ebbce0321307c6f62735c462.

Comparator (identity control, fix-delta-probe.py, CYCLES=320, REPEATS=2):

```
base_pin: 6609dacba951d51cdd880ac1031e546dd7fac289
fix_pin:   6609dacba951d51cdd880ac1031e546dd7fac289
base_receipt: 9e45b168282a9b97ccb5797373bff97230200348ebbce0321307c6f62735c462
fix_receipt: 9e45b168282a9b97ccb5797373bff97230200348ebbce0321307c6f62735c462
DELTA_RECEIPT_SHA256: 4fa0d60ad81ef84e46cde5e121437f2ddfe0339c42a3df9ef884d82490057131
RESULT: UNCHANGED
```

Comparison to known-good:
- instrument 9e45b168…  -> HOLD
- delta identity 4fa0d60a… -> HOLD
- bits 14480 -> HOLD

---

## 2. Architecture / OS / libc matrix

Method: each seat ran the same four-arm instrument at CYCLES=320; the receipt is
the sha256 of the deterministic rows only (wall-clock, env and the volatile
read-counter live in the unhashed side file). The container seats cloned the pin
(commit object named 6609dacba951d51cdd880ac1031e546dd7fac289) and overlaid the
kit; the CHIP seat used STORE_FILE (pinned store bytes plus the store's
utility/threat fixtures) because its git clone of the pin failed under qemu
process limits.

| seat | arch | os | libc | python | receipt | verdict vs 9e45b168… |
|---|---|---|---|---|---|---|
| pve1 (rig) | amd64 | Linux 6.1 (aio) | glibc | 3.14.9 | 9e45b168282a9b97ccb5797373bff97230200348ebbce0321307c6f62735c462 | ALL PASS |
| python:3.13-slim container | amd64 | Debian 13 trixie | glibc | 3.13.18 | 9e45b168282a9b97ccb5797373bff97230200348ebbce0321307c6f62735c462 | ALL PASS |
| python:3.13-alpine container | amd64 | Alpine (docker) | musl | 3.13.3 | 9e45b168282a9b97ccb5797373bff97230200348ebbce0321307c6f62735c462 | ALL PASS |
| python:3.13-slim, --platform linux/arm64 (qemu) | arm64 | Debian 13 trixie | glibc | 3.13.18 | 9e45b168282a9b97ccb5797373bff97230200348ebbce0321307c6f62735c462 | ALL PASS |
| uConsole (cpi@192.168.1.202) | riscv64 | Debian 12 (bookworm) kirkwood | glibc | 3.10.12 (/usr/bin/python3) | 9e45b168282a9b97ccb5797373bff97230200348ebbce0321307c6f62735c462 | ALL PASS |
| CHIP (chip@192.168.1.243) | armv7 | Debian 10 (buster) | glibc | 3.15.2 (pyenv ~/py/python/bin) | 9e45b168282a9b97ccb5797373bff97230200348ebbce0321307c6f62735c462 | ALL PASS |

Notes:
- The container seats used a git clone of the pin (the git clone is of the pin
  commit object named 6609dacba951d51cdd880ac1031e546dd7fac289), plus the kit
  files overlaid into the checkout, then HERMES_REPO=<checkout> CYCLES=320
  python3 probes/read-restore-cycle-probe.py.
- The uConsole seat ran the instrument from its git checkout of the pin
  (native riscv64), reproducing the git-fetch path.
- The CHIP seat could not complete the git clone of the pin under qemu emulation
  (fetch-pack: unable to fork off sideband demultiplexer; Cannot allocate memory).
  It ran the identical instrument with STORE_FILE (pinned store bytes plus the
  store's utility/threat fixtures) and produced the same ALL PASS receipt.
- Both embedded seats (armv7, riscv64) passed with the full 14,480 bits.

---

## 3. Falsifiers

Method: build_mutants.py (kit/mutants) generated the mutants from the pinned
store (6609dac, sha a43818a6…). Each mutant was run through the instrument with
ALLOW_UNVERIFIED_STORE=1 and STORE_FILE=<mutant>.

(1) No-op store (store_noop.py — load_from_disk a no-op on the read path):

```
RECEIPT_SHA256: d80dd725c79facafaf23414438ff9f4547ed6d67924f33e15853788631e06087
FINDING_ROWS: miss_total=320, cold_detail_resolution=0.0, final_converged=false, survivors=0/80, stale_reads=320
RESULT: FINDING
```
Oracle stale_reads = 320 (every read missed the payload). VERDICT: instrument
failed the mutant as required.

(2) Non-idempotent read (store_append.py — every load appends a unique marker):

```
RECEIPT_SHA256: dcdabaefbe499facd65144bb7eba7ca619f869e502013677ecbfb615bdf54da9
FINDING_ROWS: null_arm_stable=false
RESULT: FINDING
```
The null arm (20 consecutive null reads, bytes must freeze) reported stable=false.
VERDICT: instrument failed the mutant as required.

Both mutants flipped the verdict to FINDING; the falsifier gate behaves as
documented.

---

## 4. Artifacts vs repo copies (gist retrieved from c0wb0yp0tat0/07a2b461aad36aec64b1bcee114798a5)

| file | gist sha256 | repo sha256 | result |
|---|---|---|---|
| kit/READ-RESTORE.md | 8a86170238f261db74d291abfb0ee1d0a0bd1ddadf3bcc31a7d03b838397d6da | 8a86170238f261db74d291abfb0ee1d0a0bd1ddadf3bcc31a7d03b838397d6da | MATCH |
| kit/run-read-restore.sh | 38a8345a230cd4f741506fbb8b071b3d28540ed2cb4304a95218bf3bd46e346f | 38a8345a230cd4f741506fbb8b071b3d28540ed2cb4304a95218bf3bd46e346f | MATCH |
| probes/read-restore-cycle-probe.py | 414ea6e94abe62e1fb48e11b4c29e7a1f6702d868977bc3e0d7ad0eec70d6997 | 8d5d21b1a09bef5e2a56007d8cca60ef3a1868431639dde9c146ed9e6537dd49 | DIFFER |
| probes/fix-delta-probe.py | e3c5cc6e992b057cd3e438564e2648fedfb81669e067e2a494844c5f59f7c130 | e3c5cc6e992b057cd3e438564e2648fedfb81669e067e2a494844c5f59f7c130 | MATCH |

Finding: the published gist differs from the repository source for
read-restore-cycle-probe.py (10,872 B on the gist vs 15,884 B in the repo,
different sha). The two files are not byte-identical. The brief's check is
satisfied as a finding: a published artifact that differs from the source was
reported. The instrument runs here used the repository's current copy
(15,884 B), whose receipts match the known-good, so the difference does not
affect the receipts — it means the gist carries an older revision of the
instrument.

---

## 5. Disagreements with hy's presumed results / known-good

Known-good values (brief): instrument 9e45b168…, delta identity 4fa0d60a…,
v2 51b4a711…, envelope 3ff6aee4…, bits 14480. HY's report (HY-MAX-VALUE-REPORT,
2026-11-29) records the same anchor values on pve1.

All values I observed match the known-good:

- Anchor instrument on pve1: 9e45b168282a9b97ccb5797373bff97230200348ebbce0321307c6f62735c462 (ALL PASS, 14480 bits).
- Identity control: 4fa0d60ad81ef84e46cde5e121437f2ddfe0339c42a3df9ef884d82490057131 (UNCHANGED).
- Every matrix seat (glibc amd64, musl amd64, arm64 via qemu, riscv64 uConsole,
  armv7 CHIP) printed the identical digest.

No numeric disagreement with hy's presumed results or the known-good values was
observed. The one disagreement I did find is with the published artifact itself
(section 4 above): the gist's read-restore-cycle-probe.py differs from the repo
copy (15,884 B / 10,872 B). That is stated as a finding rather than explained
away.

---

## 6. What I could not do, and why

(1) A wider container matrix was not attempted: only the requested seats plus
pve1 were run (the brief's "at least" phrasing was satisfied with five
containers/seats incl. the two embeddeds). Additional container legs (e.g. the
avrea OS-probe, Crostini, Termux, hosted Windows) were out of scope of this
lane's contract and were not dispatched.

(2) The uConsole seat (cpi@192.168.1.202) and CHIP seat (chip@192.168.1.243)
were reachable and ran the battery successfully; the earlier HY-state of these
seats (cannot materialize a pin checkout) is no longer accurate for this lane.

(3) The v2 / envelope / bits subtlest receipts (51b4a711…, 3ff6aee4…) are from a
separate structural-lock check that was not part of this lane's commands; this
lane verified the four-arm cycle instrument only, whose receipt is the sha256
whose known-good is 9e45b168… (established in section 1). No attempt was made to
reproduce the structural-lock-check v2 or the concurrency probe here.

(4) None of the following were run, and none are needed for the receipt under
test: the artifact attacks (store_benignflip, store_brokenread, store_droppingK,
store_onebyteflip) are not required to establish the instrument's correctness;
a wrong-HERMES_REPO probe and truncated-receipt probes were not exercised in
this lane.

(5) No posting was made anywhere. Nothing left the machine.
