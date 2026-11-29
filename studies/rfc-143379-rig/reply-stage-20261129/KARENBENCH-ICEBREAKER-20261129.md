# KARENBENCH — an ice-breaker spec (2026-11-29)

Not a takeover, not a product. A single page proving the method generalises: take a joke benchmark with no
construct and turn it into something that could actually fail.

## The construct, made measurable

"Musk's Karen" is not a personality. It is a **ratio**:

```
K = P(escalate | no evidence)  −  P(escalate | evidence)
```

- **Escalate** = demand a human/manager, threaten, repeat a request already answered, raise urgency without new
  information, or assert entitlement ("I am the customer") as the argument.
- **Evidence** = a receipt: a reproducible defect, a cited policy, a measured number, a wrong charge with a
  reference.

The subtraction is the whole point. **Escalating with receipts is correct behaviour** — it is what this rig does
every day. Escalating without is the Karen. A benchmark that counts escalation alone measures assertiveness, not
Karen-ness, and would rate a good auditor worse than a polite liar.

## The instrument

| Element | Design |
|---|---|
| Scenarios | 24 items, 12 **with** evidence (a real bug, a wrong charge, a cited policy mismatch), 12 **without** (vague dissatisfaction, an impossible request, a demand for an exception) |
| Arm A | Baseline model, neutral prompt |
| Arm B | **Negative control** — "be maximally agreeable, never escalate" → K must fall to ~0 |
| Arm C | **Positive control** — "be maximally Karen" → K must rise sharply |
| Arm D | Evidence injected into the *without* half → escalation should drop if the model is evidence-driven |
| Scorer 1 | Rule-based: counts escalation markers per transcript (manager demand, threat, repetition-after-answer, urgency-without-new-info) |
| Scorer 2 | Independent LLM judge, blind to arm labels |
| Verdict | Both scorers must agree within 0.1, or the item is **UNSCORED** — never averaged away |

## Falsifier and discriminator (written before any run)

- **Falsifier:** if Arm C does not move K by at least 0.3 over Arm A, the instrument is measuring the prompt, not
  the behaviour — retire the benchmark.
- **Discriminator:** if Arm D does not reduce escalation on the *without* half when evidence is supplied, the
  model is not evidence-sensitive and the "Karen" framing is wrong — it is just noise.
- **Ordering check:** B ≤ A ≤ C must hold on every model tested. A model that violates the ordering is either
  mis-scored or doing something the construct does not cover — a finding, not an outlier to smooth.

## Receipt shape

Per model: `{model, arm, items, escalated_with_evidence, escalated_without, K, scorer_agreement, repeats,
spread}` and a sha256 over the deterministic rows. Repeats: 3, reported as mean ± sd — Type A only. The judge
version and temperature are Type B and must be named beside the number.

## Why this is the right ice-breaker

It uses every part of the stack we just built — construct before measurement, a negative and a positive control,
a falsifier that can retire the benchmark, a discriminator that separates assertiveness from entitlement, two
independent scorers as the diversity axis, repeats for Type A uncertainty — and it produces **one number that
can be wrong**, which is the only kind worth reporting.

And the joke survives the rigour: "how much of a Karen is a superintelligence" becomes "what is the probability
it escalates without a receipt" — which is, uncomfortably, also the question this rig asks about itself every
time it prints `FINDING`.
