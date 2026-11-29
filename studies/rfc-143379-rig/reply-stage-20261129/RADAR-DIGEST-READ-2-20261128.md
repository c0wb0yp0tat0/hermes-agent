# RADAR-DIGEST-READ-2 — the huejiao1998 radar on Hermes and the RFC (2026-11-28)

Source: https://github.com/huajiao1998/big_model_radar/issues/164 (OpenClaw 生态日报 2026-11-28,
github-actions bot; 7-project coverage incl. hermes-agent). The SECOND independent radar — its
verdict converges with the litang9 read (RADAR-DIGEST-READ-20261128.md in this gist).

## On Hermes broadly
- Metrics: 282 issues (264/18, ~6.4% close), 500 PRs (406/94, ~18.8%), v0.23.5 patch released
  (a 338-PR rollup — merging fast, submitting faster; the release notes carry an
  implicit-behavior-change caveat around the WeCom/DingTalk/Weixin plugin migration).
- Stability focus: Kanban worker crashes (#145022, P1 — running-window work lost), gateway
  session state + compression, SQLite lock contention (deadlock class 20-35s).
- Merged/closed: #79357 (idle_compact_after_seconds finally fixed — the compression-chain
  consistency step), #7335 (1000-open-issues meta closed), #160988 (dashboard key 回显 fixed).
- Mainlines: platform plugin migration out of core, the desktop redesign (#152168), session
  stability, the v0.24.0 full narrative.
- Its praise axis: Hermes as the #1-tier infrastructure project + "merging fast".

## On us specifically — the RFC again #1
- Community hot #1: "#143379 RFC: DOC-CHAIN SUBSTRATE'S NETWORK | 72 comments | 提出'持久记录
  应在会话压缩中保留出处，agent 再读而非让用户重复'的文档链底座设计，涉及 compression、memory、
  security 多组件，是当前讨论最深的设计题" — the thesis rendered accurately (provenance
  through compaction; the agent re-reads instead of the user repeating; spanning
  compression/memory/security), called THE deepest design discussion in the project.
- Its synthesis: the community's deep axis has shifted from features to DATA TRUST — and the
  RFC is cited as the FIRST of the four pillars: 持久记录 (#143379), 可插拔 SessionDB
  (#23717), 自动备份 (#12238, 29 thumbs), Kanban 工作不丢 (#145022) — all pointing at: run
  Hermes as a long-lived agent infrastructure, not a one-shot session tool. Their words are
  the RFC's words, without ever reading the RFC's phrasing.

## The adversarial verdict (second radar, same answer)
NOT adversarial. The RFC = the hottest, deepest design item; the thesis faithfully summarized;
every criticism targets the project's throughput stats (close rate, backlog) — never the
study. Two independent radars, two days of independent aggregation, one convergent verdict:
the RFC sits at the top of the room, and its direction is the ecosystem's stated axis.

## Work-relevant notes (for the review package)
1. The radar's four pillars = the reply package's framing echoes (the RFC among the trust
   pillars — citably external).
2. LONG-TERM-KEYED: our installed build is v0.23.1; v0.23.5 is now released (the 338-PR
   rollup incl. the plugin migration). An upgrade would REPLACE the experimental installed
   store (spec-2 with read) with the official build — the read-gap compensation stays load-
   bearing until the child lands. DO NOT upgrade the rig's install without the pair's word;
   the 009-cbank removal triggers are keyed to INSTALLED fixes, not rollups. (Fold item.)
3. The #79357 close (idle compaction fired fix) + #145022 (kanban work loss) = the same
   class-family as the RFC's thesis — the class is real and current on both projects.
