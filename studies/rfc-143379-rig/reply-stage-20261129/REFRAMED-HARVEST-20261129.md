# THE HARVEST, REFRAMED ONTO OUR ACTUAL PROBLEMS (2026-11-29)

The cron's mapping went *paper → our shapes*. This one goes **our open problem → the paper's mechanism → the
test we build → the falsifier**. Only rows where the mechanism changes a decision survive. All six arXiv IDs
verified resolvable; both READY issue targets verified on-point; `#116673` mislabeled by the cron (it is a
document-chain feature, not an observability layer) and is dropped.

## The table

| # | Our open problem (tonight's, verbatim) | The mechanism the paper names | What we build | The falsifier that would kill it |
|---|---|---|---|---|
| **1** | **The instrument's own checks passed while three holes existed.** Only an external adversary found them; the fourth was found by a record the instrument never looked at (the child's stderr). | 2611.29807 — *the improver's self-checks miss ~half its failures; a monitor built from normal records catches most.* | **The AoA lane as a standing artifact**: every published instrument ships with its attacker and its caught/missed table, not just its verdict. Already written into `instrument-falsification`; the missing piece is making the attack run **mandatory in CI**, not manual. | If the attack lane and the instrument agree on everything for three instruments in a row, the lane is decoration — retire it or re-scope it. |
| **2** | **A green CI job produced zero receipts** (Debian 11 "succeeded" with `git: not found`). The job conclusion said delivered; nothing arrived. | 2611.11840 — *delivery ≠ usage: a memory can deliver a correct answer while the evidence is insufficient.* | **Point-of-use evidence check**: every workflow step must print a receipt token; the job fails if the token is absent, regardless of exit code. One `grep -q RECEIPT_SHA256` per step, and a `tokens_expected` count in the job summary. | If a step can print a token without doing the work (a hardcoded echo), the check is fooled — so the token must be a hash of measured rows, never a literal. Test that with a mutant that echoes the known-good digest. |
| **3** | **`SKILL_PRUNED` markers**: compaction discards the load-bearing text and leaves a placeholder that looks like a citation. `#86421` is the same symptom. | 2611.26435 — *selective compression during head-of-line stalls; never compress the load-bearing; separate summarizer queue.* | **A "load-bearing" classification** in the fold: an entry is load-bearing if a later receipt cites it (anchors, receipts, falsifiers) — those are never compacted; everything else may be summarized. Measurable: count of `SKILL_PRUNED` markers that resolve to nothing. | If the count of stale markers does not fall after classification, the classifier is wrong; if it falls but a cited entry is lost, the classifier is dangerous — check by re-resolving every cited handle post-compaction. |
| **4** | **`#11548` — `memory(action="read")` unhandled in the dispatcher.** Our probe now reports `NOT-CALLED` / `CALLED-FAILED` / `CALLED-OK`. | 2611.11840 again, at the call site: *the evidence must be checked where it is used.* | **The counter is the instrument for that issue**: three states plus the snapshot cross-check, runnable in their contour in one command. | If a store that never routes `read` still reports `CALLED-OK`, the counter is measuring the wrong entry point — the mutant exists and must fire. |
| **5** | **Failure memory and success memory compete for the same budget** (`#5320` limits; `002-lessons` vs `009-wins`). | 2611.33612 — *failure memories broaden coverage, success memories sharpen execution; maintain separately.* | **Keep the two segments separate with provenance**, and never let a win overwrite a lesson. Already policy; now measurable: every entry carries its polarity and the anchor budget is reported per polarity. | If separating them changes no retrieval outcome in a spot-check, the separation is ceremony — say so and collapse it. |
| **6** | **Stale rules and stale markers**: the fold can preserve a rule whose condition no longer holds. | 2610.25950 — *rule-drift must be detected actively; passive waiting scores ~62% on proactive exploration.* | **A drift check**: every standing rule carries the condition that would retire it; a scheduled pass re-tests those conditions and flags rules whose condition is now true. | If no rule ever retires in a month, either the rules are immortal (unlikely) or the check is not running — instrument the check itself. |
| **7** | **The fold and the anchor edit** (what we do every session). | 2611.30965 — *test-time RSI: in-context + in-weight refinement, +13.9%.* | **Nothing.** The mapping is analogy, not mechanism: we have no in-weight step, and calling an anchor edit "lossless internalization" predicts nothing. Parked with the reason. | — |

## What this changes tomorrow (ranked, all cheap)

1. **Receipt-token gate in every workflow step** (row 2) — closes the class of "green job, zero output" that already bit us once. ~20 lines of workflow YAML.
2. **AoA in CI** (row 1) — the attack lane runs on every instrument change and its caught/missed table is the artifact.
3. **Load-bearing classifier** (row 3) — the direct answer to `SKILL_PRUNED` and to `#86421`; measured by stale-marker count.
4. **`#11548` comment with the counter** (row 4) — the only public move in this batch that hands someone a working instrument for their exact bug.

Rows 5–6 are confirmations of existing practice with a measurement attached; row 7 is parked.

## The one-line reframe

The harvest is not telling us to adopt six mechanisms. It is telling us that **the failures we spent tonight
finding by hand are a known class, with published names** — self-check blindness, delivery without usage,
compression that eats the load-bearing — and that each has a cheap, testable counter. That is gold because it
turns three nights of accident into a checklist.

## The fold contract, reframed

The cron reported three obligations: (a) append to `009`, (b) steer the two READY lanes, (c) roadmap unchanged.
Reframed onto our problems, each has a sharp edge it did not name:

- **(a) The append is a receipt, not a log line.** A dated line that nothing later cites is decorative. The test:
  can a future session answer *"which finding caused which change?"* from the entry alone? If not, the fold is a
  diary.
- **(b) The two steers are the AoA principle applied to our own lanes** — and they are *unverified until the lanes
  run*. The honest status is "steered, untested." A steer that never produces a changed receipt is a wish.
- **(c) "No new class named" is the correct outcome and should stay boring.** A storm that names a new class every
  night is pattern-matching; one that confirms three existing classes and parks a fourth is doing its job.

## The enrichment proposals, reframed and verified

| Proposal | Target | Verified? | Reframed claim (what we can actually defend) |
|---|---|---|---|
| Point-of-use certified evidence in the write gate | `#135039` — *budget enforcement + acceptance pipeline at write time* (open, 15 comments) | **Yes**, on-point | "A write accepted today can be unusable at read time; the acceptance check belongs where the memory is *used*, not only where it is written. We have a probe that distinguishes never-called from called-and-failed." |
| Dual-polarity consolidation with provenance | `#11548` — *handle `memory(action="read")` in dispatcher* (open, 5 comments) | **Target is real, but the cron paired the wrong paper** — `#11548` is a dispatcher gap, not a consolidation question | The defensible claim for `#11548` is the **read-invoked counter** (`NOT-CALLED` / `CALLED-FAILED` / `CALLED-OK`), which measures exactly the unhandled-action class the issue names. Dual-polarity belongs in a different thread or none. |
| AoA mandatory for agentic code | `#116673` | **No** — that issue is *"let MEMORY.md anchor a chain of documents"* (open, 29 comments), not an observability layer | Drop the target. The claim survives without an issue: an instrument's attack lane is part of the instrument. |
| Rule-drift detection | (no verified target) | — | Parked: needs the retirement-condition design (row 6) before it has anything to say in public. |

**The rule this batch re-proves:** a cron's *finding* can be sound while its *target* is wrong. Verify the target
with `gh api` before drafting a single sentence — the same rule as "a digest is not evidence," applied one level
down.

## What the whole thing actually says

Six papers, one fold contract, four enrichment proposals — and the reframe collapses them to **three cheap
counters and one public instrument**:

1. a receipt token per workflow step (delivery is proven, not concluded);
2. the attack lane in CI (the self-check gap is closed by an adversary, not by more self-checks);
3. a load-bearing classifier that reports stale markers (compression must not eat what is cited);
4. the read-invoked counter, handed to `#11548` as a working probe.

Everything else is confirmation of practice, or parked with a reason. That is the gold: not six mechanisms, but
three counters and one instrument — each with a falsifier written before it runs.
