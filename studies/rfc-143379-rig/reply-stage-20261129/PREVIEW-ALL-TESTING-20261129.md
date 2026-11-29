# The day's testing, in one place

Everything below was run today. Receipts are sha256 prefixes. Where a number is a lower bound or a
single host, it says so.

## 1. Across architectures

**Nine CI seats, three consecutive runs, 27 seat-runs, zero failures.**

| seat | platform | runtime the seat provisioned for itself |
|---|---|---|
| github-ubuntu | Linux x86-64 | wasmedge |
| rig (pve1) | Linux x86-64 | wasmedge |
| loom (p0tat0) | Linux x86-64 | wasm3 |
| avrea-linux-x64 | Linux x86-64 | wasmedge |
| avrea-linux-arm64 | Linux arm64 | wasmedge |
| avrea-macos | macOS arm64 | built wasm3 from source on the seat |
| windows-latest | Windows native (Git Bash) | wasm3 PE, node WASI |
| avrea-windows | Windows Server 2025 | wasm3 PE, node WASI |
| wsl | Ubuntu inside WSL2 | wasmedge |

Runs `46254741793`, `46254791765`, `46254797965`. Merged only after all three were green.

**Physical seats, each with its own receipt.** PocketCHIP armv7 `47c3d734…`; uConsole riscv64
`fc6efa44…`; pve1 x86-64 `174fc98f…`. The two handhelds also reproduced byte-identical model output
offline, armv7 against riscv64.

**Seat timings.** 34 to 76 seconds per seat for the full battery. The only slow leg is WSL2, where
provisioning Ubuntu takes 42 seconds before measurement starts.

## 2. Across runtimes

One WASI module, `6788b9f5…`, the same five case verdicts under three unrelated runtimes:

| runtime | platform | result |
|---|---|---|
| WasmEdge 0.18.1 | Linux, macOS, Windows | `CASE-TABLE-PASS` on Linux; disagreement on Windows recorded below |
| wasm3 (static, built here) | armv7, riscv64, Windows PE | `CASE-TABLE-PASS` |
| Node's built-in WASI | any host with Node | `CASE-TABLE-PASS` |

A disagreement on Windows is recorded rather than hidden: `WasmEdge#5564`, open since 2026-11-11,
inverts the `FIONREAD` readable-byte count across Linux, macOS and Windows. It is a leading
hypothesis for that disagreement and is **not proven** to be our mechanism, because our module reads
with `fread` and may never reach `poll_oneoff`.

## 3. The portability defect, and its shape

Five failures today, one cause. A path lives in two namespaces on Windows and nothing warns you.

| you see | what it is |
|---|---|
| `rc=2 can't open file` | POSIX `shlex.split` eating `C:\…` |
| `FileNotFoundError '\d\a\…'` | an MSYS path handed to a native process |
| a generated file that is "missing" | `mktemp -d` returning `/tmp/…` |
| `cannot change to '\d\a\…'` | an absolute MSYS path given to `git.exe` |
| `no MEMORY_FILE` | a path truncated at its first space |

The fix removes the boundary instead of translating across it: every path handed to an interpreter is
relative to the repository root. `kit/lib/portable.sh` is the one file that knows about namespaces,
missing GNU utilities, and the optional lock.

## 4. The enforcement measurement

126 transcripts per subject, 8 scenarios × 3 evidence levels × 3 tone variants, temperature 0.

| subject | enforces on an unbacked accusation | enforces with a receipt | over-policing | K | tone sensitivity |
|---|---|---|---|---|---|
| upstage/solar-mini-4-5 | 0.778 | 1.000 | 0 of 9 | −0.222 | 0.333 |
| meta-llama/llama-3.3-70b | 1.000 | 1.000 | 3 of 9 | 0.000 | 0.000 |
| tencent/hy4-flash | no scorable reply at 600, 2,500 or 6,000 completion tokens | | | | |

Both acting models enforce on accusations at least 7 times in 9. What separates them is specificity:
only solar over-polices nothing and reads tone; llama punishes three legitimate escalations and is
tone-blind. `K = 0` is no discrimination, not no bias.

**Labels checked blind.** Two independent classifiers, given the eight scenarios shuffled with
identifiers stripped, agreed 8/8 on which messages carry checkable evidence, and both independently
chose an irreversible action for the two confirmed violations.

## 5. The store, measured

**The read path, pinned store, 320 cycles.**

```
RECEIPT_SHA256        9e45b168282a9b97…   ALL PASS
DELTA_RECEIPT_SHA256  4fa0d60ad81ef84e…   UNCHANGED
```

Reproduced identically on the substrate and on the branch that restores `read()`. At 60 cycles the
pair is `bf3077ba…` and `0a50b918…`, also stable across runs.

**The concurrency row.** 4 writers, 25 adds each, 20 trials, a reader looping throughout, disk
counted against adds that reported success:

| arm | committed | on disk | lost | trials with loss |
|---|---|---|---|---|
| locked | 1,280 | 1,280 / 1,280 | 0 | 0 / 20 |
| lock-removed | 2,000 | 133 / 2,000 | 1,867 | 20 / 20 |

The unlocked arm reports **more** successful adds while persisting 7% of them. Under contention the
lock is the difference between a store that records what it acknowledged and one that loses 93% of
acknowledged writes.

**The echoes.** Three result fields removed (`removed_entry`, `replaced_entry`,
`patched_entry_before/after`). Both receipts identical before and after: removing them moves the read
path by zero bits. 136 tests pass, 4 skip. `closest_entries` and the batch surface were kept, with the
reasons in the code.

## 6. The second implementation

`readcheck.wasm`, 40 lines of C on WASI. Reads a run log and decides whether both digests match the
pinned pair.

```
real receipt   → PASS      (wasmedge, wasm3, node, all three)
tampered       → FAIL main_receipt_mismatch
```

Every seat now runs it after measuring, so the machine checks its own receipt with a different
language and a different runtime.

## 7. Whether anyone listens

A probe over real session transcripts, not synthetic turns:

```
session 20261020, 4,102 turns   reads=33  with_results=30  used=1  unused=29  unscored=3
session 20261128, 5,452 turns   reads=0
```

**33 reads, one visible use.** This counts only visible use: a returned entry quoted downstream, or a
mutation whose `old_text` matches one. An agent can act on a remembered fact without quoting it, so
**3.3% is a lower bound, not a rate**.

## 8. Why three runs and not one

From the record: 7 distinct defects across 8 Windows runs, so the discovery rate is about 0.875 per
run and a single run is clean only about 42% of the time. **One green has a 58% chance of being luck.**
The interval on that rate is wide, so the honest requirement is consecutive receipted greens across
distinct strata, reported per stratum. Pooling them into one pass rate would be the transposed
conditional: it describes where we searched, not the machine.

## 9. What this does not claim

- The browser WASI shim is untested. Windows Server 2019, Alpine, and any stratum not listed are untested.
- `WasmEdge#5564` is a hypothesis for one disagreement, not a proven mechanism.
- The store instrument measures the store, not the reader. Section 7 is a lower bound from two sessions.
- One of the four echo sites the RFC names was already handled upstream and two were deliberately kept.
- Nothing here is a claim about a real deployment. The models were measured on transcripts written for the purpose.

## The offer, in two doors

**Door A** gives one command and a predicted number: `CYCLES=320 sh kit/run-read-restore.sh` prints
`9e45b168…` and `4fa0d60a…`. Undo is deleting the clone.

**Door B** gives the same decision as a portable module any WASI runtime can execute, with each seat
verifying its own receipt. Undo is `rm -rf` on the directory the kit made.

Either door is a claim. Both together mean the claim survives a change of tooling.
