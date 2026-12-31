# tests/verify-fixture/ — synthetic fixture for the junfu-verify works-battery

Additive to `c0wb0yp0tat0/lyomenos` (a pinned mirror of `xngg1021/lyomenos`).
Everything here is synthetic: provider-shaped stubs, placeholders, and an exact
pinned copy of the probe8 3-pin payload. **No real credentials, endpoints, or subject
data.** Loopback-only where code runs locally.

- `providers/<p>.json` — 6 config-shaped stubs (`127.0.0.1:9` placeholders). IN the allow-list.
- `selection/aliases.json`, `adoption_state.json` — pre-registered reads.
- `pinned/{probe8.py,pins.tsv,anchor.txt,seam/corpus.txt}` — exact pre-registered payload
  (`d40309a08638` / `5fa32386d856` / `240f55ace35e` / `de2eab3fb165`).
- `providers/*.auth.json`, `*.login.json`, `credentials/login-adoption.json`,
  `PLACEHOLDER-UNRELATED-*.md` — deliberately OUTSIDE the allow-list: "unrelated reads"
  the wave-1 T2 guard refuses when adoption is declined. Never read by the passing job.
- `works_battery.py` — the harness: T2 semantics + I1-I5 + probe8 3-pin leg + receipt.

The inventory is built by directory listing only; content reads go through the guard.
The `fixture_tree_sha12` in the receipt is a content-addressed digest over the whole tree
(computed after the audited trace, as a receipt property, not a T2 read).

See `WHAT-TO-CHECK.md` in the fork root for the three re-runnable assertions.
