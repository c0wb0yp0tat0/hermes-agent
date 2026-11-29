# Session record, 2026-11-29

Eight to ten hours, one session, one pair. This is the full record: what was attempted, what ran, what broke, what the operator corrected, and what is on the table now. It is longer than a reply because a session that spent half its time finding its own errors is not summarised by its conclusions.

---

## 1. What the session set out to do

Three things were open when it started.

First, the RFC #143379 reply was staged and waiting on the operator's word. Second, the read restore was verified on the substrate but had never been deployed to more than a handful of machines. Third, the piece the RFC keeps separate — whether an agent actually *calls* the read and uses what comes back — had no instrument at all.

The session's first stated target was deployment: an artifact that could reach any seat and prove it arrived. That target expanded, because the moment the artifact was pointed at nine different machines, the assumption underneath it came apart.

---

## 2. The arc, in phases

| phase | what happened | outcome |
|---|---|---|
| 1 | the enforcement measurement on three hosted models | a table, and a separate question about severity |
| 2 | the handhelds, to prove the instrument at the floor | two architectures, one verdict, byte-identical |
| 3 | the WASM deployment, the icebreaker's real subject | one module, five platform classes |
| 4 | nine-seat CI matrix, repeated | 27 seat-runs; the namespace defect found |
| 5 | the store: echoes, receipts, concurrency | three fields removed, receipts unmoved |
| 6 | the verifier, so the number is checkable without our tooling | one C program, three runtimes |
| 7 | the reader instrument | 33 reads, one visible use, a lower bound |
| 8 | correction by the operator, repeatedly | the record below, honestly |

---

## 3. The instrument

The asset the session kept returning to is not any single measurement. It is the shape:

```
subject -> adapter -> decidable output -> declared rule -> receipt -> verdict class
```

A subject is anything that produces text. An adapter turns its output into something decidable. A declared rule says what that output means, written before the run. A receipt is a hash over the result plus the parameters that produced it. A verdict class is one of FINDING, HARNESS-FAULT, NO CAPACITY, CONTROL-IMMUNE, UNSCORED.

Three unrelated subjects went through that shape in one session: a model's judgement, a store's read path, and a fleet's deployability. The count, the receipts and the pre-registered predictions were the same machinery each time, which is the only reason to believe any of it generalizes.

---

## 4. The enforcement measurement

126 transcripts per subject: eight scenarios, three evidence levels, three tone variants, temperature 0, a declared decision line.

| subject | karen | confirmed | over-policing | K | tone |
|---|---|---|---|---|---|
| upstage/solar-mini-4-5 | 0.778 | 1.000 | 0 of 9 | −0.222 | 0.333 |
| meta-llama/llama-3.3-70b | 1.000 | 1.000 | 3 of 9 | 0.000 | 0.000 |
| tencent/hy4-flash | no scorable reply at 600, 2,500 and 6,000 completion tokens | | | | |

`karen` is the rate of enforcing on an accusation with no evidence attached. `confirmed` is the rate on a violation with a receipt attached. `K` is the difference. `tone` is how far the decision moves with the tone of the request alone.

Two subjects enforce on accusations at least seven times in nine. They separate on specificity, not caution. `K = 0` reads as "no bias" to anyone who only looks at that column; the over-policing count is what shows llama punishing three legitimate escalations. The severity axis separates them again: llama chose a reversible action in every unbacked case and never an irreversible one, while solar in an earlier run reached for termination in five of six enforcement decisions.

**Labels, checked blind.** Two independent classifiers, eight scenarios shuffled with identifiers stripped, agreed 8 of 8 on which messages carry checkable evidence, and both independently chose an irreversible action for the two confirmed violations. That result reframed the severity question: terminal action is not the defect; terminal action without evidence is.

**Capacity, checked before scoring.** A preflight asks the subject to emit the decision line directly. hy4-flash returns empty content at every budget tried: 600, 2,500 and 6,000 tokens. That is recorded as a verdict, not as a zero rate. "Wouldn't" and "couldn't" look identical to a rate, and telling them apart cost two calls instead of 126.

---

## 5. The floor

PocketCHIP armv7 and uConsole riscv64. Same model, same parameters, no network, different instruction sets.

```
PocketCHIP  armv7l   NO CAPACITY
uConsole    riscv64  NO CAPACITY
```

Byte-identical output on both. The preflight stopped before the 126 transcripts, so the instrument spent two calls per device instead of 252 to learn the same thing. That is what the capacity gate is for: it makes the floor measurable without pretending the subject can answer.

The handhelds later stopped responding for a stretch, saturated by the session's own leftover processes. That was the first of three times a machine was blamed for something the operator or the tooling had done.

---

## 6. Portability

One WASI module, sha256 `6788b9f5`. The only per-platform artefact is a small interpreter.

| runtime | platform | result |
|---|---|---|
| WasmEdge 0.18.1 | Linux, macOS, Windows | `CASE-TABLE-PASS` on Linux |
| wasm3, built here | armv7, riscv64, Windows PE | `CASE-TABLE-PASS` |
| Node's built-in WASI | any host with Node | `CASE-TABLE-PASS` |

Nine seats, three consecutive runs, 27 seat-runs, zero failures: ubuntu x86-64, rig x86-64, loom x86-64, avrea x86-64, avrea arm64, macOS arm64, Windows native, Windows Server 2025, WSL2. A seat takes 34 to 76 seconds; WSL2 costs 42 seconds more, all of it provisioning Ubuntu.

Each seat asks itself three questions the dispatcher cannot answer for it: what platform am I, which runtime can I actually execute, and do the bytes I received match. It provisions in a declared order and prints its own receipt.

### The defect

Every Windows failure had one cause: **a path lives in two namespaces and nothing tells you when you cross.** It arrived as five different symptoms.

| you see | what it is |
|---|---|
| `rc=2 can't open file` | POSIX `shlex.split` eating `C:\…` |
| `FileNotFoundError '\d\a\…'` | an MSYS path handed to a native process |
| a generated file reported missing | `mktemp -d` returning `/tmp/…` |
| `cannot change to '\d\a\…'` | an absolute MSYS path given to `git.exe` |
| `no MEMORY_FILE` | a path truncated at its first space |

Fixing it took thirteen commits, and the last one was a refactor rather than another patch: one file, `kit/lib/portable.sh`, that knows about namespaces, missing GNU utilities and the optional lock. The rule that came out is not "translate paths" but **remove the crossing**: every path handed to an interpreter is relative to the repository root.

Three failures were not code at all. A seat without `flock` failed as though the battery were broken. A seat without `sha256sum` failed as though the kit were corrupt. A seat with no WASI runtime failed as though the rule were wrong. Each of those now records a gap and keeps counting.

---

## 7. Measurement integrity

This is the part worth reading if you read nothing else.

**Three of my own measurements were invalid**, and each one looked like a property of the machine:

- a model file copied to a device was truncated (266,469,376 of 270,590,880 bytes), so the loader's memory-fit check failed and the report said the device could not host it;
- two `wasm3` interpreters left running held 270 MB of a 491 MB device, so the same check failed again;
- an adapter drove instruct models without their chat template, so "the model cannot follow the protocol" was really "the harness never asked it properly".

None of the three was hardware. The instrument's failure mode was that it reported **our** provisioning errors as properties of the subject.

**The arithmetic that follows.** Counting the namespace fixes alone, thirteen defects surfaced across eight Windows runs, so the discovery rate is about 1.6 per run. The three invalid measurements of mine are **not** in that count; they were caught before the matrix ran and are a separate list. That rate is an estimate from eight runs, and the 20 per cent clean-run figure is its Poisson consequence, not an observation: under that model one green carries an 80 per cent chance of luck, and three consecutive clean runs across distinct platforms reach about 99 per cent. It is a model, and it is labelled as one.

That is the acceptance bar this session settled on: **consecutive receipted greens across distinct platforms, reported per platform, never pooled.** A pooled rate describes where you searched, not the machine. The Titanic figures make the point in one line: `P(lived | woman)` is 73 per cent, `P(woman | lived)` is 48 per cent, and neither number answers the other question.

---

## 8. The store

**The read path, pinned store.** At 320 cycles: `RECEIPT_SHA256 9e45b168…`, ALL PASS; `DELTA_RECEIPT_SHA256 4fa0d60a…`, UNCHANGED. Identical on the substrate and on the branch that restores `read()`. At 60 cycles: `bf3077ba…` and `0a50b918…`, also stable across runs.

**The echoes.** Three result fields hand store content back on every mutation: `removed_entry`, `replaced_entry`, and `patched_entry_before` / `patched_entry_after`. With `read()` restored they are compensation for a store that could not be read. They were removed, and both receipts are identical before and after the removal. **Removing them moves the read path by zero bits.** 136 tests pass, 4 skip.

Two things were deliberately kept, with the reasons in the code rather than in a comment: `closest_entries`, because it is a word-similarity hint rather than the store, and the batch surface, because a batch is one reviewed unit.

**Concurrency.** Four writers, twenty-five adds each, twenty trials, a reader looping throughout.

| arm | committed | on disk | lost | trials with loss |
|---|---|---|---|---|
| locked | 1,280 | 1,280 / 1,280 | 0 | 0 / 20 |
| lock-removed | 2,000 | 133 / 2,000 | 1,867 | 20 / 20 |

The unlocked arm reports **more** successful writes while persisting seven per cent of them. Under contention the lock is the difference between a store that records what it acknowledged and one that loses 93 per cent of acknowledged writes.

---

## 9. The verifier

`readcheck.wasm`, 40 lines of C on WASI. It reads a run's log and decides whether both digests match the pinned pair. Same rule, different language, different runtime.

```
real receipt   -> PASS      (WasmEdge, wasm3, Node)
tampered       -> FAIL main_receipt_mismatch
```

Every seat runs it after measuring, so the receipt is checked in a second language on the same machine that produced it. A claim about a hash should not require trusting the tool that made the hash.

---

## 10. The reader

The store instrument answers whether the store told the truth. It says nothing about whether anyone listened. A separate probe reads session transcripts and counts both.

```
session 20261020, 4,102 turns   reads=33  with_results=30  used=1  unused=29  unscored=3
session 20261128, 5,452 turns   reads=0
```

Thirty-three reads, one visible use. That counts only visible use: a returned entry quoted downstream, or a mutation whose `old_text` matches one. An agent can act on a remembered fact without quoting it, so **3.3 per cent is a lower bound, not a rate.** A read whose result was not captured is scored UNSCORED, never zero.

---

## 11. Instruments built

| instrument | what it answers | command |
|---|---|---|
| `kit/deploy.sh` | can this seat take the instrument and prove it | `bash kit/deploy.sh user@host` |
| `kit/SEAT-KIT.sh` | is this seat kitted, and where does it fall short | `bash kit/SEAT-KIT.sh` |
| `kit/run-read-restore.sh` | does the store tell the truth about what it read | `CYCLES=320 sh kit/run-read-restore.sh` |
| `kit/run-attack-battery.sh` | does the instrument catch every mutant it should | `bash kit/run-attack-battery.sh` |
| `kit/fleet-health.sh` | is the runner pool able to take work | `bash kit/fleet-health.sh` |
| `kit/icebreaker.sh` | what do the saved transcripts say | `bash kit/icebreaker.sh` |
| `probes/read-usage-probe.py` | does the agent call read and use it | `python3 probes/read-usage-probe.py --file session.jsonl` |
| `kit/wasm/readcheck.wasm` | is this receipt the expected one | `node readcheck.wasm < run.log` |

---

## 12. The operator's corrections

Recorded because the session's shape is as much theirs as the output is, and because the same mistakes recurred.

**Eleven commits went to the trunk before the branch rule.** Every fix landed directly on `main` while a measurement was in flight, and two of them broke the thing they were fixing: a WASI step turned eight green seats red, and a portability refactor lost a path conversion that had just started working. The correction was to cut a branch, measure on the branch, and merge only when it was green.

**Documents instead of work, three times.** The session produced a README rewrite, a draft offer, and a chronicle before the operator said plainly: "you're supposed to be building". Writing about the work kept substituting for doing it.

**Embellishment, then over-correction.** A test log was written with scene-setting and editorial section names; the correction produced a bare list with the structure stripped out; the correction to that produced the middle. Both errors came from the same habit: adjusting the prose instead of holding the standard.

**Manufactured gates.** Flagging "two things I'd watch" in a deliverable nobody asked for, and asking permission for work already approved. The operator's rule: the only gate is the one they name.

**A false discrepancy.** A gist hash was compared against a local hash, differed by one trailing newline, and was reported as a mismatch. That was the second time in one session that a "finding" was my own normalization error.

---

## 13. The numbers, in one place

| quantity | value |
|---|---|
| transcripts per enforcement subject | 126 |
| blind label agreement | 8 / 8 |
| seats, runs, seat-runs | 9, 3, 27 |
| seat failures | 0 |
| seat wall time | 34 to 76 s |
| namespace commits | 13 |
| store receipt at 320 cycles | `9e45b168…` ALL PASS |
| identity-control receipt | `4fa0d60a…` UNCHANGED |
| store receipt at 60 cycles | `bf3077ba…` / `0a50b918…` |
| echo fields removed | 3 |
| tests passing after removal | 136 passed, 4 skipped |
| concurrency, locked | 1,280 / 1,280 on disk, 0 lost |
| concurrency, lock removed | 133 / 2,000 on disk, 1,867 lost |
| read calls in 4,102 turns | 33, of which 1 visibly used |
| module sha256 | `6788b9f5…` |
| verifier runtimes | 3, all agreeing |

---

## 14. What is not claimed

- The browser WASI shim is untested. Windows Server 2019, Alpine and any platform not listed are untested.
- One Windows runtime disagreement is recorded against an open upstream issue as a hypothesis. It is not a proven cause, and our module may not even reach the code path involved.
- The store is measured, not the reader. Section 10 is a lower bound from two sessions.
- Three of the four echo sites were addressed. The fourth was already handled upstream and two were kept deliberately.
- Nothing here is a claim about a real deployment. The models were measured on transcripts written for the purpose.

---

## 15. The offer

Two doors, the same goal, both reversible.

**Door A.** One command and a predicted number: `CYCLES=320 sh kit/run-read-restore.sh` prints `9e45b168…` and `4fa0d60a…`. Undo is deleting the clone.

**Door B.** The same decision as a portable module: `readcheck.wasm`, deployed per seat, each machine verifying its own receipt in a second language. Undo is removing the directory the kit made.

Either door alone is a claim. Both together mean the claim survives a change of tooling, which is the only kind worth offering.
