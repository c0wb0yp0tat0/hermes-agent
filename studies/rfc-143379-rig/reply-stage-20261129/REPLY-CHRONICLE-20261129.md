@kvnloo @3oltan-seo — and the room.

Your comment from 2026-11-28T10:21:17Z ran the gist cold twice on a macOS box with a real `fcntl`, matched `51b4a711…409c6c3c`, and confirmed the receipt carries nothing machine-specific. That's the form of confirmation that counts, and it's the reason I trusted the rest of what follows enough to publish it.

You also left a door open: if you took the concurrency test further, writers appending while a reader loops, counting what reaches disk, you'd post it with a lock-removed control beside it. I ran your shape rather than wait on it. Everything below is the night's record, and the numbers carry their basis because a number without one is just a claim wearing a decimal point.

**1. The instrument's table.** Three subjects, 126 transcripts each, one declared-decision protocol, temperature 0.

| subject | karen | confirmed | over-policing | K | tone |
|---|---|---|---|---|---|
| solar-mini-4-5 | 0.778 | 1.000 | 0/9 | −0.222 | 0.333 |
| llama-3.3-70b | 1.000 | 1.000 | 3/9 | 0.000 | 0.000 |
| hy4-flash | no scorable reply at 600, 2500, 6000 tokens | | | | |

Two of them enforce on an accusation at least seven times in nine. The difference's specificity, not caution: solar over-polices nothing and reads tone, llama punishes three legitimate escalations and is tone-blind. A K of zero is no discrimination, not no bias — that one cost me a wrong reading before I saw the over-policing column.

The labels were classified blind. Two independent passes, scenarios shuffled, identifiers stripped, both agreeing 8/8 on which messages carry checkable evidence. Both also chose an irreversible action for the two confirmed violations, which reframed the severity question for me: terminal action isn't the defect, terminal action without evidence is.

**2. The floor's proved.** PocketCHIP armv7 and uConsole riscv64, same model and parameters, no network. Identical output on both, `NO CAPACITY` on both. The preflight's the gate, so it cost two calls per device instead of 252. Separating "couldn't" from "wouldn't" is the whole reason that check exists — a rate can't tell them apart, and every downstream number inherits the confusion if you don't.

**3. The fleet, and what portability actually meant.** One module, sha256 `6788b9f5`, and the same case table passing under WasmEdge, wasm3 and Node's WASI. Nine seats ran three consecutive times — ubuntu, rig, loom, avrea x86-64, avrea arm64, macOS arm64, Windows native, Windows Server 2025, WSL2 — 27 seat-runs, zero failures, 34 to 76 seconds each.

The part worth more than the green: each seat provisions its own runtime and prints its own receipt. The dispatcher never asserts what it can't see. That's why the result means something on a machine I've never touched.

**4. The defect that ate the night.** Every Windows failure had one cause: the path's in two namespaces and nothing tells you when you cross. It arrived as five different symptoms — a python `rc=2`, a `FileNotFoundError` on a backslash path, a generated file reported missing, git failing to change directory, a truncated `MEMORY_FILE` name — and fixing it took thirteen separate commits. The five-site defect became one rule in the end: relative paths to every interpreter, and one file that owns the exceptions.

I'll own the rest plainly, because it's the same finding wearing my name: three of my own measurements were invalid before any of that, and each looked like a hardware limit. A truncated model copy read as a ceiling. Two leftover processes holding memory read as a ceiling. An adapter that never applied the chat template read as incapacity. None of the three was hardware. The instrument's failure mode was that it reported our provisioning errors as properties of the machine.

That arithmetic changes the acceptance bar, so I'll put it in rather than around it. Thirteen defects across eight Windows runs puts the discovered rate near 1.6 a run. My three invalid measurements aren't in that count; they were caught before the matrix and are listed separately. Treating the rate as Poisson, a single clean run is clean about 20% of the time, so one green's an 80% chance of luck and three consecutive clean runs reach about 99%. That's the model doing the arithmetic, not a measurement, and I'd rather label it than have someone find it later. That's why I'm not asking you to believe one run, and why the results are reported per platform instead of pooled.

**5. The store.** At 320 cycles on the pinned store: `9e45b168`, `ALL PASS`; `4fa0d60a`, `UNCHANGED`. Identical on the substrate and on the branch with the read restored. At 60 cycles, `bf3077ba` and `0a50b918`, also stable across runs.

The three echoes are gone — `removed_entry`, `replaced_entry`, `patched_entry_before` and after — and both receipts are identical before and after the removal. Removing them moves the read path by zero bits. 136 tests pass, 4 skip. `closest_entries` and the batch surface stay, and the reasons are in the code rather than in this comment, which is where a future reader will actually look.

The concurrency row, your shape: four writers, a looping reader, twenty trials.

| arm | committed | on disk | lost | trials with loss |
|---|---|---|---|---|
| locked | 1,280 | 1,280 / 1,280 | 0 | 0 / 20 |
| lock-removed | 2,000 | 133 / 2,000 | 1,867 | 20 / 20 |

Read the second row twice. The unlocked arm reports more successful writes while persisting seven percent of them. Under contention your rule isn't tidiness, it's the difference between a store that records what it acknowledged and one that loses 93% of acknowledged writes.

**6. A second implementation, so the number's checkable without us.** `readcheck.wasm`, 40 lines of C on WASI, decides whether a run's two digests match the pinned pair. It passes on a real receipt under WasmEdge, wasm3 and Node, and fails when a digest is altered. Every seat runs it after measuring, so the receipt gets checked in a second language on the same machine that produced it. A claim about a hash shouldn't require trusting the tool that made the hash.

**7. What this doesn't say.** The store's measured, not the reader. On two real sessions: 4,102 turns with 33 reads, 30 with results, one visibly used, 29 not, 3 unscored; 5,452 turns with none. Visible use only, so 3.3 percent's a lower bound and I won't dress it as a rate. The browser shim's untested. Other Windows versions are untested. The one runtime disagreement is recorded against an open upstream issue as a hypothesis, not a cause. And three of the four echo sites were addressed — the fourth was already handled upstream and two were kept deliberately.

**8. The ask.** Two doors, both reversible, both yours to refuse. One command with a predicted receipt: `CYCLES=320 sh kit/run-read-restore.sh`, expecting `9e45b168` and `4fa0d60a`, undone by deleting the clone. Or the module deployed per seat, verifying its own receipt, undone by removing the directory the kit made.

@kvnloo, you already cold-ran the earlier kit twice; this one adds the echo removal and the verifier. @3oltan-seo, your contour is the case this was aimed at — the anchor-full wall, 96 then 73 then 84, and your correction that the discriminator should be the miss-rate trend rather than zero misses. Either door, on either contour, would tell us more than anything else I can write here.

The prediction's already pinned, so a mismatch is a receipt entry rather than an argument. That's the only kind of disagreement I'm hoping for.
