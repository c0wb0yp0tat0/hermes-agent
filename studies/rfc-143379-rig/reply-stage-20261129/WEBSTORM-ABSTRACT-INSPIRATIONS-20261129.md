# ABSTRACT INSPIRATIONS — a cross-domain storm for the instruments (2026-11-29)

Searched, not recalled. Six mechanisms from six fields, each mapped onto an instrument we actually have open,
each with the test it would force and its cost. Ranked by what it would change.

## 1. Metrology — the uncertainty budget (GUM, JCGM 100:2008)

**Mechanism.** A measurement result is never just a number: it carries a *combined standard uncertainty* built
from Type A components (statistical, from repeated observations) and Type B components (judgement, from
specifications and prior knowledge). The calibration chain is explicit, and each link states its uncertainty.
Source: JCGM 100:2008 §4 (Type A/B), §5 (combined uncertainty).

**Our gap.** Our receipts are exact digests with **zero stated uncertainty**. We know the digest is identical
across sixteen environments, but we have never published the *spread* of the numbers inside it (misses, cold
detail, bits) across repeated runs on one seat.

**The test it forces.** Run the instrument five times per seat and publish `mean ± sd` for each numeric row, with
the Type B component named (e.g., "platform assumption: scheduler noise not characterised"). A receipt that
carries its own uncertainty is a different class of object from one that doesn't.

**Cost:** one workflow, five repeats, ~2 minutes per seat.

## 2. Certificate Transparency — append-only by construction, not by convention

**Mechanism.** CT logs are Merkle trees: append-only, cryptographically assured, publicly auditable, with
*consistency proofs* that a later version contains everything in an earlier one. Monitors watch for misbehaviour.
Source: certificate.transparency.dev/howctworks.

**Our gap.** The memory chain is append-only **by rule**, not by construction. Nothing prevents a rewrite, and no
proof exists that today's chain contains yesterday's.

**The test it forces.** Each chain entry carries `prev_hash`; a `chain-verify` job recomputes the hash chain and
publishes a consistency proof (the head hash). Then a rewrite is detectable by anyone, not just by us.

**Cost:** a small script + one line per append; the proof is the head hash.

## 3. Jepsen — name the consistency model before testing it

**Mechanism.** Distributed-systems testing starts by naming the model (linearizable, sequential, read-your-writes)
and then records operation *histories* to check against it. Loss counts alone do not identify a model violation.
Source: jepsen.io/consistency/models.

**Our gap.** The concurrency probe reports `lost_total`, not a history. We say "0 lost / 1,280" without stating
which consistency model that demonstrates.

**The test it forces.** Record `(op_id, start, end, result, on_disk_after)` for each write; check the history
against *read-your-writes* and *monotonic reads*. Then the claim becomes "the locked path is linearizable for
single-object appends", which is falsifiable in a way "0 lost" is not.

**Cost:** moderate — one probe rewrite, same runtime.

## 4. Information bottleneck / rate–distortion — compaction needs a distortion measure

**Mechanism.** Compression is a rate–distortion trade: you choose what to keep by choosing a distortion measure
against a target variable. Without a distortion measure there is no notion of "too lossy".
Sources: Tishby & Zaslavsky, arXiv:1503.02406; PMC10968930.

**Our gap.** Compaction has a rate (tokens) but **no distortion measure**. `SKILL_PRUNED` is the symptom of an
unmeasured distortion.

**The test it forces.** Define distortion as *fraction of cited load-bearing handles that no longer resolve* after
a fold, and report it beside the token rate. `kit/load-bearing-scan.py` already computes the numerator; the fold
needs to run it before and after.

**Cost:** low — the scanner exists; the discipline is running it on every fold.

## 5. Safety cases (GSN) — every claim needs a named evidence node

**Mechanism.** A safety argument is an explicit graph: Goal (claim) → Strategy → Solution (evidence). A claim
without a solution node is an unargued assertion, and reviewers are trained to look for exactly that.
Source: GSN Community Standard v3; SCSC GSN paper.

**Our gap.** The reply and the chain mix claims and evidence in prose. A reader cannot mechanically tell which
sentence is backed by which receipt.

**The test it forces.** For the instrument's three headline claims, draw the GSN: claim → strategy → evidence
(receipt digest + seat). Any claim that cannot name a solution node gets deleted or demoted to "hypothesis".

**Cost:** low — a document, not code; and it kills overclaiming by construction.

## 6. Immunology — two signals before an alarm (danger theory)

**Mechanism.** A detector that fires on "non-self" alone produces autoimmunity. Danger-signal models require a
second, contextual signal before responding — signal 1 (anomaly) plus signal 2 (danger context).
Source: "Sensing Danger: Innate Immunology for Intrusion Detection" (Nottingham repository).

**Our gap.** Our falsifiers fire on a single signal: the verdict differs from the anchor. We do not require the
*difference to matter* — i.e., that the differing row is load-bearing.

**The test it forces.** A FINDING must satisfy two conditions: (1) the digest differs from the anchor, and
(2) the differing row is named as load-bearing (a cited handle, a miss count, a convergence flag). A difference
in an unhashed side field never raises a FINDING — which is precisely the mistake we made with the Windows stub.

**Cost:** low — the comparator already prints per-arm deltas; add the load-bearing check.

## What this storm is not

It is not six new features. Three of the six (1, 4, 5) are *reporting discipline* — they change what we publish,
not what we build. Two (2, 6) are small code. One (3) is a real rewrite and should wait until the battery is
stable on all seats.

## The single highest-value adoption

**Number 1, the uncertainty budget.** Every receipt we publish would gain a spread, and the lab's central claim —
"the same digest everywhere" — would stop being a bit and become a measurement with a stated uncertainty. That is
the difference between "we saw the same number" and "we measured the same thing".
