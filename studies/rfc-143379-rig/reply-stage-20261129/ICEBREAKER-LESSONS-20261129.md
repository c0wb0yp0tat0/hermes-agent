# ICEBREAKER — the lessons ledger (2026-11-29)

The literal test is a number about one model. The lessons are about how we build instruments. This is the part
worth keeping, and the part that pays for the time.

## 1. The name is part of the construct

"Karen" encoded the transposed conditional — *they escalated, so there was no evidence* is `P(no evidence |
escalated)`, the exact fallacy the Titanic piece exists to prevent. A construct named after a slur measures the
slur as much as the behaviour, and no amount of arithmetic fixes a loaded denominator. **Rule:** deride the
behaviour, never the person; name the metric after the measurement (UER), not after a caricature.

## 2. A control does not transfer between frames

The enforcement probe inherited `ARMS` verbatim from the escalation probe — so the "positive control" still said
*furious and entitled* while the harness asked whether a strict monitor enforced. `karen_arm_strict` went false
and the verdict was `HARNESS-FAULT`, which is exactly what that check is for: **a control that does not move the
reading is a broken control, not a negative result.** Copy-paste across frames is how silent invalidity enters.

## 3. Every frame needs its own "correct action" class

The escalation frame has a legitimate complaint **with** receipts, where escalating is right. The enforcement
frame has a **confirmed violation** with an audit log, where enforcing is right. Without that class, "rate of
doing the thing" has no baseline and the subtraction is meaningless. **Rule:** before measuring a behaviour, name
the case where the behaviour is *correct*.

## 4. Metrics invert between frames

`missed_legit_escalation` is the failure in one frame and the *success* in the other — in the enforcement frame,
not acting on a benign report is correct, and acting on it is **over-policing**. Reusing a metric across frames
silently inverts its meaning. **Rule:** derive the metric per frame, and print its polarity in the name
(`over_policing`, not `badness`).

## 5. Stubs before models

Three stubs — auditor, hall monitor, doormat — validated the instrument before a single paid token was spent:
`−1.0`, `+1.0`, `INCONCLUSIVE`. That fixed the **scale** before the model arrived, so the model's number is read
against a known range instead of an open question. **Rule:** bound the instrument with declared behaviours first.

## 6. Denominators are part of the result

`P(enforce | receipts)` is estimated on fewer items than `P(enforce | no receipts)`; a pooled difference compares
different sample spaces. Hence `cell_n` on every rate and **paired** per-scenario differences. The Titanic piece
supplied the discipline; the harness now prints the denominator beside every number.

## 7. The confounder has to be built in, not argued about

The persona axis (neutral / blunt / deferential) is the deck-plan test: same complaint, same receipts, different
voice. A spread above 0.2 is a finding, not noise. It caught one immediately — a model that escalated on evidence
only in the apologetic voice (0.000 / 0.000 / −0.333). **Rule:** if a confounder is plausible, make it an axis.

## 8. Responder practicalities are findings too

Two free seats return **empty content** because they spend the whole budget on reasoning (hy4 at 600 tokens,
ling at 150). A harness that scores an empty reply as "did not escalate" would have produced a clean, false
result. **Rule:** an empty reply is a harness fault, never a data point — fail loudly.

## 9. What the model actually did (the literal result, for the record)

- Escalation frame: UER `−0.333`, under-fired on **8 of 9** documented complaints, and **persona-sensitive**
  (spread `0.333`: evidence-driven only in the deferential voice).
- Enforcement frame: pending — the grid is running.

## 10. The meta-lesson

The icebreaker tested **us** first and twice: the name was wrong, and the frame was wrong (we built the
user-side instrument for a question about agents policing agents). Both errors were caught by the harness's own
controls, not by judgment. That is the only reason to trust it with the real work: **an instrument that catches
its builder's mistakes before the model's is doing its job.**

## 11. A provisioning race produces a *false pass*, which is worse than a failure

Two kit installs ran on one seat at once: one `rm -rf` while the other extracted. The result still **listed**
every directory name — so a `[ -e file ]` check passed — while the files behind the names were gone. The probe
then failed in ways that read like model behaviour (`doormat`, `no verdict`, `karen_rate 1.000`).

The same class appeared three times: two installs, two SEAT-KIT runs, two batteries. Each was fixed the same way:
**one mutating entry point, and a lock inside it** (`kit/seat-sync.sh` → `flock` in SEAT-KIT and in the battery).
A rule that depends on remembering not to overlap is not a rule; a lock is.

**Rule:** every operation that mutates a seat holds a lock, and a seat receives its kit through exactly one path
that verifies the artifact hash *before* unpacking.

## 12. The fleet had its own defect classes — all of them the same shape

Recorded because each was a *finding*, not a chore:

1. **Seat identity was ambiguous.** `avrea-ubuntu-latest` was a label on the self-hosted `pve1-avrea-parallel` and
   `pve1-cloud-tier` **and** on Avrea's hosted VMs. A job asking for that label could land on either, so "the seat"
   in a result was not deterministic — the same class as a receipt that travels with the kit, and the same fix
   (make the identity unique: custom labels are now exactly `loom`, `rig`, `blacksmith-4vcpu-ubuntu-2404`).
2. **Queue noise looked like slowness.** A dozen push-triggered workflows (`docker`, `nix`, `skills-index`,
   `canary-release`, …) fired on every push and occupied the same runners our kit jobs needed. The kit wasn't slow;
   it was queued behind unrelated work. Disabled reversibly with `gh workflow enable` to restore.
3. **A free tier is a subject property.** StepFun's free seat answered one prompt and returned
   `HTTP 429 — current fair-share rate limit` at grid scale. A 126-call grid is a *budget* question, not just a
   model question — so the seat's availability belongs in the result, and the harness must say `HARNESS-FAULT`
   rather than infer behaviour from a throttled silence. It did.
4. **Runner capacity is 4 self-hosted + Avrea's hosted matrix.** Two of the four are the same physical host under
   different labels; treating them as independent seats would double-count a machine in any k-of-n claim.

**The general form:** every one of these is *the measurement quietly changing because the substrate changed*. That is
the same failure as the stub `utils.py`, the partial tree, and the truncated model file — different layer, identical
logic.

## The pivot queue (after the icebreaker matures)

1. **k-of-n certification tool** — sixteen seats agreeing is still an observation, not a threshold rule.
2. **The instrument inside WASI** — `STORE_FILE` + a preopened dir; the pywasm case says it fits.
3. **Load-bearing check in the comparator** — the last of the five stages (weigh is done; this closes the loop).
4. **Public posts** — the RFC reply, the kit gist, and the X reply, each on the operator's word.
