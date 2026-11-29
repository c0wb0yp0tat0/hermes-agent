# THE MULTI-LEVEL FINDING — single-surface multi-writer without a contract (2026-11-28)

The 5-Why + storm (FIVE-WHY + STORM-VERDICT docs) rooted tonight's operational churn at the
machinery level. The operator's lens: the root generalizes — it is ONE finding at SEVERAL
levels of this work, and the same mechanism (isolate each writer or contract the shared
surface) is the fix at every one.

## The finding's statement

A shared surface with multiple writers and NO explicit mutual-exclusion contract degrades
toward loss — at every level where it appears. The degradation has the same fingerprint
everywhere: surfaces vanish/overwrite silently, actors burn rounds re-finding them, and the
first writer to notice an absence is blamed instead of the missing contract.

## The level map (each facet, its evidence, its contract)

| Level | The shared surface | The writers | Tonight's evidence | The contract that fixes it |
|---|---|---|---|---|
| Machinery (the fleet) | one checkout | the harness/lanes + the sibling/watcher + the press | vanish ×N, HEAD.lock ×10+, index-vanish, launch-deaths, steer-wall | per-actor worktrees + no-autostash (storm-verified) |
| The memory store (the RFC's own layer) | MEMORY.md / USER.md | the agent's writes + the write-gate + compaction + (absent) the read | the read-gap: the summary replaced the record while actors relied on it; the spec-1-vs-2 debate; the anchor-first parked rule | the two-writer rule + the structural lock = the store's mutual-exclusion contract (the child's envelope) |
| The rig's own memory anchor | MEMORY.md (97%) | the session's writes + the curation machinery's staged batches | the batch-watcher's pending pile (49) + the approve-before-apply gate | the curation gate = the memory level's contract (already standing: never apply unattended) |
| The layer's home | ~/.hermes (one home, the docs' explicit "one agent per Hermes home") | the gateway, multiple profiles, multiple sessions | the docs' own warning (two writers compound each other's entries) | one agent per home, or per-actor homes = the worktree rule at the filesystem level |
| The ecosystem (the radar's trust axis) | long-lived session records + backups | compaction, the gateway, crash-restart, users | the four trust pillars (#143379 / #23717 / #12238 / #145022) + Kody's own state.json-corruption example | backups + re-readable records + the write-gate — same contract, named "data trust" |
| The conversation itself | the session transcript | the head + the lanes + the compaction of long contexts | the krecency gate's FAIL + the pinning/retention science | pins + the two-N window = the contract at the content level |

## The generalized mechanism (the unification)

The worktree doctrine IS the two-writer rule generalized; the child's structural lock IS the
worktree rule at the file level; the curation gate IS the worktree rule at the memory level;
the pin IS the worktree rule at the content level. One invariant across all six levels:

**Every writer gets its own surface (or an explicit, tested mutual-exclusion contract on the
shared one); loss is the symptom of the missing contract, never the writer's fault alone.**

## What it means for the ongoing work

1. The child's envelope gains the generalization line: spec-1's structural lock is not a
   POSIX detail — it is the store's per-writer isolation contract, the same mechanism the
   fleet needs at checkout scale. The spec-1-vs-2 debate is a contract-shape debate, not a
   lock-preference debate.
2. The reply package's trust framing gains the mechanism: the four pillars are one class at
   four surfaces; the kit measures the class's consequences (the falsifier = the surface's
   re-readability; the discriminator = the contract's absence signal).
3. The fleet layout recommendation (per-actor worktrees + no-autostash) = the machinery
   level's instance of the same invariant; its probe is the two-way door.
4. The pile's approve-before-apply gate = the memory level's instance, already standing —
   the finding explains WHY it must never be relaxed.
