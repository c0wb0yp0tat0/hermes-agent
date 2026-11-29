# STORM-VERDICT — per-actor worktrees (the root fix for the vanish/contention class, 2026-11-28)

The 5-Why (FIVE-WHYS-VANISH-CLASS-20261128.md) rooted the class: SINGLE-SURFACE
MULTI-WRITER WITHOUT A CONTRACT. The web storm (cross-referenced, 2 queries × 5 sources)
verified the mechanism and the field's canonical practice — with receipts.

## The field's doctrine (storm receipts)

1. git-worktree's own doc: multiple working trees on one repository share "everything except
   per-worktree files such as HEAD, index" — the per-worktree lock namespace.
2. CodeClaude's worktrees guide + CodeHarness: one session per worktree = "a separate copy of
   the files to edit, so one session can build a feature while a second fixes a bug"; the
   CodeHarness table: worktree isolates working files / index / branch — it does NOT provide
   task scope or authority (task packets still bound the worktree's purpose).
3. Kody Wildfeuer's shared-repo rules — the direct doctrine: "Use git worktrees, not branches
   on main. Any process that's going to write more than a single atomic commit gets its own
   worktree... WITHOUT IT, EVERY OTHER RULE IS PATCHING AROUND THE FACT THAT PROCESSES ARE
   STEPPING ON EACH OTHER'S WORKING TREES." Plus its autostash warning — the fold's
   pull-rebase dance is EXACTLY Kody's class: "git pull --rebase --autostash looks safe. It
   is not, when automation is also writing to the same files."
4. laimonade: collisions that survive worktrees = tracked-file conflicts moved to the merge,
   the SHARED STASH (five agents stashing push onto one stack — commit in progress instead),
   repo config, ports, local databases. Worktrees don't sandbox the machine.

## The fit-check (every receipted class → the mechanism)

| Receipted class (this session) | Mechanism that removes it |
|---|---|
| files/dirs vanish mid-run (F5, the fold dances, briefs2/logs2 deaths) | per-worktree working files — the sibling's checkout in ITS worktree cannot touch ours |
| HEAD.lock fold-step deaths (10+ tonight) | per-worktree HEAD/index locks — the error's own docs: locks live in .git/worktrees/*/ |
| the vanished index (the MORE-3OLTAN surgery) | per-worktree index — the sibling's git operations never touch our index |
| the steer-wall / lane-realm unreadability | the lanes' ground lives in OUR worktree — always the same path, never contested |
| the fold's auto-merge/rebase conflicts (MISSION-MAP, the stash dance) | the no-autostash rule + the integration surface = a third dedicated worktree |
| launch-deaths from vanished briefs | the lane-realm + the worktree = both vanish-immune by construction |

## The boundary (the storm names what the fix does NOT cover)

Worktrees isolate repository filesystem state. They do not isolate: the SHARED STASH (rule:
commit-in-progress, never stash), shared branch refs (one checked-out branch per worktree),
ports/services/databases, and the machine itself. Task packets still bound the work surface.

## The recommendation (word-gated — the fleet layout change)

1. The shared clone gets THREE linked worktrees: head-harness (the STUDY the lanes ride),
   sibling (the watcher/archiver surface), integration (push-only press).
2. The no-autostash rule (Kody's): never pull --rebase --autostash on a branch another actor
   writes; the integration surface merges in dependency order.
3. The temp-clone fold pattern stands as the press's belt (integration-surface push).
4. The transition is a two-way door: `git worktree add` on the shared clone; rollback =
   prune + remove. The first 30 prods re-verify the class inventory against it.

## Answer to "does that help"

Yes — the field's canonical mechanism matches the rooted class exactly, and the fix is one
contract (per-actor worktrees + no-autostash), not ten covers. Every receipted class of the
night maps to a mechanism the storm confirms. The blueprint rides the queue behind the pair's
word; the two-way-door makes the probe cheap.
