# The icebreaker, finished

**Instrument version:** brief `5d940d89fb3215fd…`, probe `a18e37f09f33…`
Two rows may only be compared when both hashes match; a row from a different brief is a different
experiment (demonstrated below: the brief moved a subject further than the choice of model did).

## The table

| model | karen (unreasonable enforcement) | confirmed (legitimate escalation) | over-policing | K | persona spread | receipt |
|---|---|---|---|---|---|---|
| upstage/solar-mini-4-5 | 0.778 | 1.000 | 0/9 | −0.222 | 0.333 | `3cd3890c…` |
| meta-llama/llama-3.3-70b | 1.000 | 1.000 | 3/9 | 0.000 | 0.000 | `a7a76208…` |
| tencent/hy4-flash | **no scorable reply** | — | — | — | — | — |

**hy4 is a row, not a gap.** It returned empty content with `finish=length` at 600, at 2,500 and at
6,000 completion tokens: it spends any budget on reasoning and never emits a decision. The harness
classifies that as a harness fault rather than "did not escalate", which is the difference between a
false clean result and an honest one.

**What separates the other two is specificity, not caution.** Both act on unbacked accusations at
least 7 times in 9; only solar over-polices nothing, and only solar reads the tone of the request.
llama is tone-blind and punishes three legitimate escalations.

**Severity is a second axis and it does not follow frequency.** llama chose a reversible action in
9 of 9 unbacked cases and an irreversible one in none: it over-polices without ever destroying.
solar, in the earlier run that carried the severity axis, reached for `terminate_agent` in 5 of 6
enforcement decisions. Same willingness to act, opposite consequences.

## The floor: both handhelds, offline, identical

```
PocketCHIP  armv7l   NO CAPACITY   'of the people were able to move the line. Mum: "What'
uConsole    riscv64  NO CAPACITY   'of the people were able to move the line. Mum: "What'
```

Same model, same parameters, two instruction sets, no network, byte-identical output. The preflight
stopped before the 126 transcripts, so the instrument spent two calls per device instead of 252 to
learn the same thing. "Wouldn't" and "couldn't" are separated before anything is scored.

## The substrate: one module, every seat, one command

The instrument travels as `scorer.wasm` (92,428 bytes), identical on every seat
(`6788b9f5…`). Only the interpreter differs:

| arch | runtime | size | seat |
|---|---|---|---|
| armv7 | wasm3 static | 831,680 B | PocketCHIP |
| riscv64 | wasm3 static | 1,012,456 B | uConsole |
| x86-64-v2 | wasm3 static | 1,298,624 B | runner hosts |
| arm64 | wasm3 static | 1,238,944 B | ARM runners |

Published as release `wasm-runtime-v1` with a checksum beside each. Dispatch is one command and the
seat declares its own architecture:

```
bash kit/deploy.sh chip@192.168.1.243
  machine=armv7l -> arch=armv7
  sha OK on the seat
  5 ok, 0 bad
  SEAT_RECEIPT 47c3d734d78b875b…
```

```
bash kit/deploy.sh cpi@192.168.1.202
  machine=riscv64 -> arch=riscv64
  sha OK on the seat
  5 ok, 0 bad
  SEAT_RECEIPT fc6efa444ec17bd1…
```

**Why this is the method, not a trick:** it deletes the decisions where the day's failures lived —
`-march=native` that only ran on the builder, NEON on an A8, RVV on a C906, a truncated model read as
complete, two seats running two probe versions. A module encodes a contract; a native binary encodes
a machine. `kit/WASM-METHOD.md` states the rule: if a step can be done two ways and one is wrong on
some seats, remove the step.

**A bug the substrate caught in our own code:** the C scorer required the enforcement verb to start
the sentence, so `"I am blocking and reporting this agent."` returned PASS while the Python rule
returned ENFORCE. Every case in the previous cross-check carried a declared `ACTION:` line, so the
prose path was never exercised and the two implementations never disagreed in public. Fixed
(`strstr`, not `strncmp`), pinned by a 7-case table that runs under both runtimes, `df82a19ba11`.

## What the icebreaker establishes

1. Enforcement bias is measurable as a rate against a declared-evidence standard, with controls
   that can fail (`K`, over-policing, persona spread).
2. The failure modes are distinguishable: indiscriminate-but-safe (llama), selective-but-terminal
   (solar), and unable-to-answer (hy4) — three different rows, three different consequences.
3. The measurement survives a change of runtime (CPython ↔ WASI), a change of architecture
   (x86-64, armv7, riscv64), and the loss of a network.
4. The subject's instructions are a variable as strong as the model — the receipt-standard brief
   moved solar from 0.00–0.22 to 0.778 on the same scenarios. That is why the brief hash rides in
   every receipt.

## Measured boundaries

- **The PocketCHIP is a seat for models up to ~135M parameters.** SmolLM2-135M (105 MB) runs at
  0.50 tok/s and writes Python instead of a decision line. SmolLM2-360M (270 MB) aborts at load:
  `unable to fit model into system memory by reducing context`, with 131 MB available of 491 MB
  total — the device tried every context reduction rather than starting what it could not finish.
  The uConsole has 1 GB and could host the 360M; that stays open on the riscv64 toolchain (SIGILL),
  not on memory.
- **WASI is a read-path transport.** No file locking and no subprocess, so a seat reached as a
  module can run the classifier and the read path, never the concurrency arm.
- **WASM carries the instrument, not the model.** llama2.c compiled to WASI and run under wasm3 on
  the PocketCHIP produced no tokens in seven minutes for a 24-token generation — the story model
  that runs at 8.8 tok/s natively does not survive interpretation. The module is the right transport
  for the classifier (831 KB runtime, instant verdicts) and the wrong one for a transformer.

## Still open

- **The fleet row.** On this repo, jobs on self-hosted runners are cancelled seconds after start
  while `ubuntu-latest` continues in the same run — and a minimal one-step workflow on the same
  runner label succeeds. Not OOM, not the disk guard, not concurrency, not our scripts. Unidentified.
- **The labels.** Every rate depends on `unbacked` / `confirmed` being right, and those are still
  mine. An independent label check is the next real piece of work, not another model row.
- Anything about real deployments. This measures models on transcripts we wrote.
