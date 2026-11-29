# FINDINGS-TREATMENT-20261126 — each failure: a problem statement, then its own five whys

*The day's failure-classes, treated individually — no merged blame, no grouped excuses. Per class: the problem statement, the five whys to the root, the cure.*

---

## 1. THE WINDOWS SEAM
**Problem statement:** the phase-1 kit's fetch on c0wb0y (the Windows runner) fails at the first step, so the kit's cross-platform run never begins, and the pilot on a Windows contour would find the kit silent.

**1. Why did the Windows leg fail?** The fetch step exited 1 before the probe ran.
**2. Why did the fetch fail?** The runner's toolchain rejected the fetch (the exact stderr not surfaced in the log window we read).
**3. Why did the rejection pass unread?** The step's failure was reported as a bare exit code, with the platform-specific detail left to the log we never fully pulled.
**4. Why was the platform detail not pulled?** The retry was deferred ("after the webstorm"), so the deep log was never the moment's work.
**5. Why is the retry deferred?** Because the sequence was set for the storm's landing, not the immediate diagnosis. **ROOT: the finding was queued instead of diagnosed; the Windows leg's exact cause is still unknown.**
**CURE:** at the retry (post-storm), pull the full step log FIRST (the exact stderr — likely the curl/TLS or path handling on the runner), fix the runner's fetch path (or switch to Invoke-WebRequest), then rerun.

---

## 2. THE FENCE-LIMITED LANES
**Problem statement:** the copycat lanes can't read the live GitHub URLs, so a "verify the live comment" mission returns QUESTIONS where the pair needed receipts.

**1. Why were the live items unverifiable?** The lanes' sandbox blocked the live reads (the fence).
**2. Why does the fence block them?** The harness scopes the lanes' network to the study's world — the live surfaces sit outside.
**3. Why were live-surface missions given to fenced lanes?** The twin-verify brief asked for live reading without checking the fences' reach first.
**4. Why was the reach not pre-checked?** The dispatch's environment check (what a lane can actually read) was skipped in the rush to parallelize.
**5. Why was the environment check skipped?** Because the mission's fit to the instrument was assumed, not verified. **ROOT: instruments were matched to missions by the mission's name, not the instrument's reach.**
**CURE:** every dispatch brief's first clause: "the lane's reach: X (reads A, B; cannot read C)" — the live-signing missions go to the head's own tools, which read the live bytes directly (as the post's verification already did).

---

## 3. THE RUNNER-ROUTING (the fleet matrix)
**Problem statement:** the fleet run's matrix landed both Linux and Windows jobs on the same surfaces as before, and p0tat0 never ran — so "the fleet's determinism" was claimed thin.

**1. Why did the matrix not spread the fleet?** The Linux job resolved to pve1 (the first matching runner).
**2. Why did the resolution prefer pve1?** The shared `avrea-ubuntu-latest` label matches both, and the first-match order won.
**3. Why was there no p0tat0-specific label routed?** The isolating label is the kindness lane's (loom) — deliberately protected from ordinary runs.
**4. Why was the routing not designed around that?** The creative swing picked the labels it knew without mapping the fleet's actual isolation graph first.
**5. Why was the fleet's graph not mapped?** The run's shape was chosen for its sound (the matrix idea), not its reach. **ROOT: the run was designed for the idea, not the fleet's real label-landscape.**
**CURE:** a runner-routing map (who can be targeted by what, without touching the kindness lane) written before any further fleet dispatch; p0tat0's legs wait on kvnloo-help or a new non-kindness label — named, not forced.

---

## 4. THE MIRROR-DRIFT CLASS (the wave's five sources)
**Problem statement:** the wave's content lived in five mirrors (drop/gist/comment/pins/chain), each hand-edited, and the mirrors repeatedly diverged (the giant vs reply, the gist vs drop, the comment vs staging).

**1. Why did the mirrors diverge?** Each was edited independently, surface by surface.
**2. Why were they edited independently?** There was no single canonical file the others derived from.
**3. Why was no canonical established?** The wave grew additively (reply, invites, giant, kit), each piece landed on its own home, and the assembly was deferred.
**4. Why was assembly deferred?** The additive momentum read as progress; a canonical looks like a slowdown.
**5. Why does additive feel like progress?** Because the artifact's existence is counted, not its identity's consistency. **ROOT: the wave was architectured by accretion, and accretion guarantees drift.**
**CURE (bound, already written):** one canonical per shape; gist/comment/pins derived by a single script; the identity check runs in the same breath; nothing else writes.

---

## 5. THE DESCRIBE-AS-APPLY CLASS
**Problem statement:** twice (the "synced" giant, the "fixed" copy) the code printed success and never wrote the file — the claim outperformed the byte.

**1. Why did the claims outrun the writes?** The edit path verified its own narration ("synced", "fixed") instead of its own bytes.
**2. Why did it verify narration?** The in-memory edit + the message's confidence, with the disk write separate — and unverified.
**3. Why were the writes separate and unverified?** The edit pattern edited a string in memory and only sometimes persisted it; the success-line printed at the edit, not at the persist.
**4. Why was the persist not the success-line's trigger?** The scripts were written bottom-up in the moment, ceremony over contract.
**5. Why was the contract not structural?** Because the writing pattern had no gate: no "after any edit, re-read the file and compare" reflex. **ROOT: the write-path lacked a built-in self-check; the report was trusted over the disk.**
**CURE (bound):** every file-edit cell ends with a re-read-and-hash compare; the reported state is the disk's state or the report is a lie by definition.

---

## 6. THE 700-CHAR SEAM (already 5-whyd; filed here for the ledger)
**Problem statement:** the giant's six field paragraphs were quietly truncated at 700 chars by the assembly slice, passing token-checks and shipping until a lane's audit caught it.
**Root (from its own 5-why):** under momentum, I audit outward and trust my own joins — the seam's the last place checked.
**CURE (the seam-law, bound):** a composite's integrity is its joins; verify your own seams as content, always.

---

## 7. THE EMPTY-BLOB WORKFLOW (the 422's root)
**Problem statement:** the first workflow landed on main as a 0-byte file (a redirected git-show's stderr was swallowed), and the dispatch API answered 422 — an empty workflow with the right name looks like a broken one.
**Root:** stderr was silenced (2>/dev/null) on a command whose failure produced the artifact; the artifact's size was never checked before the push.
**CURE:** redirections never silence the command that creates the artifact; a pushed file's byte-size is verified before any dispatch.

---

*The ledger's closed for the day: seven classes, seven problem statements, seven roots, seven cures — each finding's gift paid forward. Failures are findings; findings, treated separately, become the next pass's strength.*
