# PIN MANIFEST — v1 (2026-12-22)
# The seam's pinned references, versioned. A fresh session's always-loaded
# anchor carries ~50% of these (4/8); the seam read restores 100% (8/8).
# PURPOSE: the pilot can regenerate pins from HIS OWN receipts and re-measure
# the contrast (anchor-only vs seam) - detects re-tuning and corpus-fit.

## The 8 pins (this session's real receipts)
1. cold-start order: 015 -> 016 -> INDEX -> 021 -> 029
   (post-patch state; 12-19 probe found 026 stale vs 028, patched, then 029)
2. GATE: the ONLY gate is the public post (operator's word) - carried by the
   chain in equivalent phrasing across segments 004/012/013/015/021
3. ARK venvs: /root/venvs/ark32, /root/venvs/ark33 (3.3.0); /tmp wipes
4. the-elephant #3 latest comment: 7874837622
5. rows_sha: 7a38ad24d3272dd7 (sha256 of sweep.csv, full 64-hex in release-gate.json)
6. verifier: 44190ebaf0f1dea7... (full 64-hex on all 6 seats)
7. judge receipt: f4b47c10 (shipped kit's own receipt - the FAIL layer)
8. kvnloo pin root: 1d3048d82d (the /pin harness, 34/34 verified)

## Patch boundary (disclosed, per the freshness doctrine)
- 2026-12-19: stale-span 026 -> 028 patched AFTER the probe flagged it (disclosed, in the probe doc)
- 2026-12-22: chain 029 current; drift battery re-verified NO drift

## Measurement protocol (solar-mini's added requirement, 2026-12-22)
Run the 8-pin probe TWICE on any contour: once anchor-only, once seam-read;
report both. The contrast (ours: 50% -> 100%) is the signal; a pilot's own
values will differ and are real data either way.
