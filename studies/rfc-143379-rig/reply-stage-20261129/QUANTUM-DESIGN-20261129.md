# THE QUANTUM DOMAIN, TAKEN SERIOUSLY (2026-11-29)

Not decoration. Three of our instruments are already quantum-shaped, and one genuine upgrade follows from a
fourth. Each row says what the physics actually says, what we already built, and what it forces next.

## 1. Non-demolition measurement → the null arm

**The physics.** A measurement can be arranged so that it extracts information without disturbing the state
being measured (quantum non-demolition). The alternative — a destructive measurement — makes the second reading
meaningless.

**What we already built.** The null arm: twenty reads, no writes; bytes and digest must both stay frozen
(`stable: true`) on every seat. That is a non-demolition test, and it is the reason we can say "reading the store
does not mutate it" as a measurement rather than a belief.

**What it forces.** Every future read path ships with its own no-disturbance arm. A read path that cannot
demonstrate stability is not admissible, regardless of what it returns.

## 2. Witness without tomography → the byte-level witness

**The physics.** An entanglement witness certifies that a state has a property without reconstructing the full
state — a scalar that is bounded for all separable states and violated by the one you care about.

**What we already built.** The independent byte witness: it re-reads the raw file and compares it against what
the store claims, without reconstructing the store's internal state. It catches stale and phantom reads that a
self-report cannot.

**What it forces.** A witness should *localize*, not just detect. Next version reports the first divergent entry
id (and its byte offset), so a FINDING names the row it stands on — which is also the second signal the FINDING
rule now requires.

## 3. No-cloning → provenance and the store binding

**The physics.** An unknown quantum state cannot be copied exactly. Information has one home; a "copy" that
diverges is a different state, not a duplicate.

**What we already built.** `STORE_SHA256` + `STORE_BINDING` in every receipt: the receipt binds the bytes it
actually measured, so a receipt cannot be re-derived from a different store. That is the no-cloning check in
classical clothing — and it is the hole the adversarial lane found (a byte-flipped store reproducing the
known-good digest) and that the gate now closes.

**What it forces.** Any artifact that claims to be "the same" must name the bytes that make it the same. A digest
without a bound input is a claim of identity without evidence of identity.

## 4. Repetition codes → the certification threshold (the upgrade we have not made)

**The physics.** A single physical qubit decoheres; a repetition code stores one logical bit across several
physical ones and corrects errors by majority. The protection comes from *redundancy plus a threshold rule*,
not from trusting any one carrier.

**What we have.** Sixteen seats agreeing on `9e45b168…` — but as an *observation*, not a rule. Nothing in the kit
says how many independent seats must agree before a receipt is certified, and nothing reports the per-seat
disagreement rate.

**The upgrade.** `certified(receipt) = (agreeing_seats >= k)`, with **k = 3 independent implementations** (at
minimum: two architectures and two libcs), plus an error rate per seat computed over repeated runs. Then a receipt
carries three numbers instead of one: the digest, the agreement `n/k`, and the seat error rate.

**Why it matters.** A single seat's digest is a physical qubit — it can be wrong in ways that look right. The
code is what makes the claim survivable when one carrier lies.

## 5. Parked with a reason: quantum reference frames

Relational time (no absolute clock; time is defined by correlations between systems) is genuinely close to our
hybrid clock — bits churned *is* an internal, relational time. But the mapping ends there: we have no
superposition of frames, no interference, and nothing in the design changes. Parked, with the analogy named.

## What the quantum lens actually bought

Two things, both concrete:

1. **A name and a rule for what we already do** — non-demolition (null arm), witness (byte comparison),
   no-cloning (store binding). Named instruments are auditable; unnamed ones get re-invented wrong.
2. **One real upgrade** — the repetition-code threshold. Today "same digest everywhere" is a boast; with k-of-n
   and a per-seat error rate it becomes an error-corrected measurement, which is exactly the GUM row's spirit:
   a number, its spread, and the rule that makes it admissible.
