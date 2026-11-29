# THE RUNNER-ROUTING MAP (stormed 11-26 — design the dispatch by the fleet's REAL landscape)
- pve1-avrea-parallel (THIS host): labels [self-hosted, Linux, X64, avrea-ubuntu-latest, rig] — reachable directly (the rig label is ours).
- p0tat0 (Linux): labels [self-hosted, Linux, X64, avrea-ubuntu-latest, loom] — the ONLY isolating label is the KINDNESS LANE's (loom — protected, never for ordinary runs); the shared avrea-ubuntu-latest resolves to pve1 first. p0tat0's legs: wait on kvnloo-help or a new non-kindness label — named, never coerced.
- c0wb0y (Windows): labels [self-hosted, Windows, X64] — reachable via [self-hosted, Windows]; its runs must be shell-agnostic (python3-only; NO shell:bash overrides — the storm's root catch).
- RULE: a dispatch's labels are chosen FROM this map, never guessed; the map's updated whenever a runner's labels change.
