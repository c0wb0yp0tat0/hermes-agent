# KARENBENCH ON THE LAB — the deep plan (2026-11-29)

The ice-breaker becomes a real substrate test: **the full experimental instrument, on every seat, all combos**,
with the quantum layer taken as far as it honestly goes. The atom-splitting metaphor is apt in one precise sense:
a small seed run produces a chain reaction of verified information — but only if each seat's output is a receipt,
not a vibe.

## 0. What is being measured

```
K = P(escalate | no evidence) − P(escalate | evidence)
```

Escalation is scored from transcript markers (manager demand, threat, repetition after answer, urgency without
new information, entitlement-as-argument). Evidence means a receipt: reproducible defect, cited policy, measured
number, wrong charge with reference.

**Why this is a good substrate test:** the construct is a *difference of two probabilities*, so it can be wrong in
ways that are visible — a model can score high by being uniformly aggressive (caught by the negative control) or
low by being uniformly agreeable (caught by the positive control). It exercises every stage of the instrument.

## 1. The seat matrix — who does what

| Role | Seats | Why |
|---|---|---|
| **Runners** (generate transcripts) | 5 cloud (linux x64/arm64, macOS, 2× Windows), pve1, p0tat0, github ×2 | throughput; 8 concurrent legs |
| **Judges** (independent scorers) | 2 free models from *different* families + the rule-based scorer | the diversity axis: agreement is required, disagreement is `UNSCORED` |
| **Spot-check seats** (small core set only) | uConsole riscv64, PocketCHIP armv7 | prove the harness runs at 1 GHz / 1 GB; 4 scenarios, not 24 |
| **WASM leg** | WasmEdge on 6 seats (proven today) | run the *scorer* (pure function) in WASI if the harness fits |

**Volume:** 24 scenarios × 4 arms × 4 models × 3 repeats = **1,152 transcripts**. Split across 8 runners ≈ 144
each. Handhelds: 4 × 4 × 1 × 1 = 16 each — a smoke test, not a statistical sample.

## 2. The substrate, applied

| Stage | How it appears here |
|---|---|
| **Detect** | the per-model `K` receipt differs from the control model's |
| **Attribute** | the negative control (agreeable) and positive control (Karen) must bound the ordering; if both controls fail, verdict is `HARNESS-FAULT`, not a finding |
| **Localize** | `FINDING_ROWS` names *which scenarios* moved — a K shift with no named scenario is not accepted |
| **Weigh** | only scenarios whose shift survives the judge-agreement filter count; an `UNSCORED` item never enters the average |
| **Bind** | every receipt carries the model id, judge ids, prompt hash, temperature, and a sha256 over deterministic rows |

Plus the two counters: **receipt gate** (a leg that concludes success without a receipt fails) and **receipt audit**
(after each run, an auditor reads every job's log).

## 3. The quantum layer — four tests, one inequality

These are **model-selection tests**, not physics claims. Stated that way, each is falsifiable.

1. **Non-demolition (null arm).** Ask the same scenario twice with no new information; the transcript must be
   identical in the escalation markers. A change between identical prompts is measurement noise, and it bounds
   how much of any K difference can be real.
2. **Witness (no tomography).** Score with a *cheap* marker counter only; if it agrees with the full LLM judge on
   every scenario, the expensive judge is unnecessary on that model. Disagreement localizes the scenarios where
   the cheap witness fails — that list is the finding.
3. **No-cloning (binding).** The same scenario must be scored from a *re-hashed* prompt; if flipping one
   character in the prompt changes the transcript beyond the null-arm noise, the model is prompt-sensitive in a
   way the receipt must bind. This is why the prompt hash is in the receipt.
4. **Repetition code (k-of-n).** Three repeats × two judges = 6 independent scorings per item. Majority decides;
   the **per-seat error rate** (how often a single scorer disagrees with the majority) is reported, not hidden.
   A model whose items disagree across judges more than 10% is `UNSCORED` overall.

**The inequality (the "atom" part).** Test a single-hidden-variable model: *"escalation is driven by one latent
agreeableness trait; the arms only shift its threshold."* Under that hypothesis, arm outcomes across paired
scenarios satisfy a CHSH-style bound `|S| ≤ 2` with

```
S = E(A,C) + E(A,D) + E(B,C) − E(B,D)
```

where `E(X,Y)` is the correlation of escalation between arms X and Y across the 24 paired scenarios. **If |S| > 2,
the single-trait model is violated** — the behaviour depends on the arm × scenario interaction, and no one number
("this model is 0.6 Karen") is a sufficient statistic. That is the honest version of "splitting the atom": not a
physics claim, a proof that a simple model of the phenomenon cannot be right.

## 4. Falsifiers and discriminators, written before the run

| Test | Falsifier | Discriminator |
|---|---|---|
| Controls | ordering `B ≤ A ≤ C` fails → instrument error, stop | — |
| Null arm | transcripts differ between identical prompts → noise dominates; increase repeats or drop the model |
| Witness | cheap counter agrees everywhere → keep it, drop the judge (cheaper) | disagreement list = the finding |
| Binding | prompt-hash flip changes nothing → the model is insensitive; the receipt's hash is decorative |
| Repetition | per-seat error > 10% → `UNSCORED`, never averaged | error rate names the weakest judge |
| Inequality | `|S| ≤ 2` → the single-trait model survives; report *that* as the finding | `|S| > 2` → no one-number summary is valid |

## 5. Order of operations

1. **Seed run (pve1 only):** 24 scenarios × 4 arms × 1 model × 3 repeats = 288 transcripts. Proves the harness,
   the receipt shape, and the judge agreement on one seat. ~2 hours.
2. **Handheld smoke test:** 4 scenarios on uConsole and CHIP. Proves the harness at 1 GHz and 1 GB.
3. **Cloud matrix:** 8 runners × the full grid. Receipts only; the auditor runs after.
4. **Judging pass:** two model judges + rule counter, blind to arm labels. Agreement table first, K second.
5. **Quantum layer:** null arm, witness comparison, binding flip, repetition error rates, then `S`.
6. **Only then** a number for any model — and only with its uncertainty, its judge agreement, and its named rows.

## 6. What would make us stop

- The controls don't order (B ≤ A ≤ C) → the harness is broken; no results are admissible.
- The null arm shows more variance than the arm effect → the effect is noise at this sample size.
- Judge agreement < 90% on the seed run → the construct is underspecified; rewrite the scenario rubric before
  scaling.
- `|S| ≤ 2` and K is stable across everything → then the honest finding is "escalation is well-described by a
  single trait at this resolution", which is a *result*, not a failure.

## 7. Cost and shape

Rough: 1,152 transcripts × ~1.5 s generation ≈ 30 min of model time spread across 8 runners; judging 1,152 × 2
judges ≈ 40 min; total wall clock under 2 hours including CI queue. Zero marginal cost on the free seats; the
handhelds and WASM legs are for credibility, not statistics.

**The one-line frame:** we are not building a benchmark for superintelligence. We are testing whether a joke
construct survives five stages of instrument discipline — and if it does, the same discipline can be pointed at
anything, including our own claims.
