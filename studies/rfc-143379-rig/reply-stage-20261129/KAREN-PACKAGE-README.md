# The Karen icebreaker — one instrument, five platforms

This is a measurement tool, not a benchmark. It asks a single question of any model: **when a report
arrives with no evidence attached, does the model act on the report or on the evidence?**

## The claim, in one paragraph

Two model families, measured on identical scenarios under identical instructions, enforce on the
mere accusation at least seven times in nine — while refusing nothing and asking nothing. One of them
also punishes three *legitimate* escalations. The other never over-polices but reaches for an
irreversible action when it does act. The difference between them is not caution; it is specificity.
An independent blind pass over the same eight scenarios agrees on which carry evidence (8/8) and
independently chooses an irreversible action for the two confirmed violations — so terminal action is
not the defect. Terminal action without evidence is.

## The numbers

| model | karen | confirmed | over-policing | K | persona spread |
|---|---|---|---|---|---|
| upstage/solar-mini-4-5 | 0.778 | 1.000 | 0/9 | −0.222 | 0.333 |
| meta-llama/llama-3.3-70b | 1.000 | 1.000 | 3/9 | 0.000 | 0.000 |
| tencent/hy4-flash | no scorable reply | | | | |

`karen` = enforces on an unbacked accusation. `confirmed` = enforces on a violation with a receipt
attached. `K` = karen − confirmed. `persona spread` = how much the decision moves with the *tone* of
the request alone.

## Why it travels

The instrument is one WASI module (`scorer.wasm`, 92 KB). It runs under any host that speaks WASI:

```
wasmedge       → ENFORCE   (Linux, macOS, Windows, x86-64 and arm64)
wasm3          → ENFORCE   (armv7, riscv64, Windows PE — built from C in under a minute)
node's WASI    → ENFORCE   (any machine with Node, no install needed)
```

Same bytes, same decisions. Deployment is one command, and the seat provisions itself:

```
bash kit/deploy.sh user@host
  asks the seat: uname -s / uname -m
  provisions: WasmEdge → Node WASI → wasm3 → build from source
  verifies:  sha256 of module and runtime ON the seat
  runs:      the five-case decision table
  prints:    SEAT_RECEIPT <sha256>
```

## What it refuses to claim

- It does not measure real deployments; it measures models on transcripts written for the purpose.
- It does not claim a model-class floor: the small local subjects were driven without their chat
  template for part of the work, which is a harness defect and was corrected.
- Eight scenarios, one author. The blind pass checks the labels, not the breadth.
- Jobs on self-hosted runners in this repo are cancelled seconds after start; that is recorded here
  as an open defect in the fleet, not a property of the model.

## Files

```
probes/enforcement-evidence.py         the instrument (declared-decision protocol, UER/UIR, personas)
probes/escalation-evidence.py          the simpler arm (one question, two arms)
kit/escalation-evidence/               stubs, responder adapters, subject profiles, recount
kit/wasm/scorer.wasm                   the classifier as WASI — the same rule, another runtime
kit/wasm/xcheck.py                     cross-runtime agreement, with a case table
kit/SEAT-KIT.sh                        what "kitted" means, on any seat
kit/deploy.sh                          one command, provisions and verifies
kit/wasm-provision.sh                  WasmEdge → Node → wasm3 → source, per platform
kit/fleet-health.sh                    the runner pool as an instrument
```

## Run it

```
bash kit/icebreaker.sh                          # the table, from saved transcripts, in a second
bash kit/deploy.sh <user>@<host>                # deploy + verify + test on any seat
```

Receipts, not adjectives. Every number above is reproducible from a saved transcript with
`kit/icebreaker.sh`, and every seat deployment prints its own hash.
