# CHILD-EDITS — staged deltas to the child RFC (gist 577535cda874a7fc483ff9c69d5d6c86), applied on the word

Every edit below is a public-surface write (the child gist is public and linked on the thread).
Staged now; applied only with the pair's word.

## E1 — fix bullet: the second counter (3oltan 7213322521, point 3)

Current: "A failed read attempt logs a miss — a signal, not a silent absence (3oltan-seo's
discriminator, comments 6369077436, 6376772075)."
Delta: append — "A second counter sits beside it: read-invoked (every read call increments), so the
discriminator reads three states — restored (invoked > 0, misses falling), broken (invoked > 0,
misses flat), or not called (invoked = 0) (3oltan-seo, comment 7213322521)."

## E2 — regression test: the Windows branch (3oltan 7213322521, point 2)

Current: "One regression test with real fcntl — the structural flock check…"
Delta: append — "and the same structural check under the msvcrt.locking path (the store's Windows
lock variant — the code path exists on the installed runtime; the test must cover both backends,
per 3oltan-seo's field point, comment 7213322521)."

## E3 — parked list: the anchor-first line (kvnloo 7210367328, row 2)

Delta: add under "Separated — out of this ticket (named, parked)" —
"- **The anchor-first read rule** (kvnloo, comment 7210367328): on the combined store the anchor's
lock covers everything the response derives from the anchor — the read's whole body under the
anchor lock (bar: real fcntl 50/50, lock nulled 50/50, whole body under 0/50). #141876 has no
`chain_docs`, so it belongs where the combined read ships."

## E4 — Open Questions: resolved by the pilot's field view (3oltan 7213322521)

Current: "Merged-first experiment or a narrower first slice — one ask, decided by triage."
Delta: resolve — "Answered from the field (3oltan-seo, comment 7213322521): narrower first slice —
read-restore as the minimal diff, no merged-first."

## E5 — envelope: the stateless-bar receipt moves to 6609dac (kvnloo 7211318206)

Delta: the envelope paragraph's receipt citation — add kvnloo's 6609dac rows
(0/1,028 + 0/6,566 prefixes · 50/50 + 50/50 complete · refused 50/50 vs acquired 50/50,
file sha256 a43818a6…1586a), pending the cold re-run's posted hash (prediction staged:
PREDICTION-KVNLOO-6609DAC-ROWS.md). The a9c65dc4 rows stay as the combined-store arm.

## E7 — the ONE open echo: the remove confirmation quotes the raw entry (3oltan 7213322521, P1c — measured 2026-11-28)

The full 3oltan-test suite (3OLTAN-TESTS-FULL-20261128.md) found the read side sealed BY
SHAPE (the failure responses carry no entry echoes) and ONE live site: the REMOVE-success
confirmation quotes the matched raw entry text — BLOCKED content reaches the model-facing
surface past the read. Delta: the confirmation quotes the SANITIZED marker (or omits the
entry text) — the echo sites pass the same filter as the read view. Triple-derived: the
installed design, the harness's self-repair narrative, and the kenari beam's run reached the
same site independently.
