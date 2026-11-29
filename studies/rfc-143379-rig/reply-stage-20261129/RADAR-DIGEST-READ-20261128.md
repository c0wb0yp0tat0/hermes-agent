# RADAR-DIGEST-READ — the ecosystem radar on Hermes and on the RFC (2026-11-28)

Source: https://github.com/litang9/big_model_radar/issues/772 (the OpenClaw 生态日报 2026-11-28,
github-actions bot — an automated aggregator covering OpenClaw + Hermes Agent).

## On Hermes broadly (the radar's snapshot)
- Throughput-critical: 285 issue updates / 500 PR updates in 24h; ~6.3% issue close rate; 403
  pending PRs (review throughput = the bottleneck); no release since v0.22.5; the Windows
  Kanban worker cluster unfixed; the data-loss trust wound ("worker WIP 丢失, 消息丢失,
  /memory approve all 反复失败").
- Credit where due: the WeCom/Weixin/DingTalk core decoupling (teknium1-led), MCP Tasks
  (#160974) + MCP skills publishing (#160962), the 53.7 GB shell-hook leak fixed (#160972 —
  THE #160972 IN OUR BOOKKEEPER SWEEP: the radar reports it MERGED today — the ledger gains a
  closed status on that row), skill self-improvement praised ("自主改进是最好的功能之一").
- Trends it names: the persistence layer as the next architecture watershed; compaction as the
  long-session core battlefield; thin-core + plugin catalog as the consensus; upgrades =
  retention; trust defined by data safety (#12238, 29 thumbs — "agent 学到的状态没有备份").

## On us specifically (the RFC)
1. The #1 community hotspot: "#143379（72 评论）RFC 'DOC-CHAIN SUBSTRATE'S NETWORK' — 压缩后持久
   记录的溯源保留、治理与可重读性; 压缩连续多日占据讨论榜首 — 长会话记忆管理是当前最大的架构争议点."
   — title, thesis, and standing rendered faithfully (not garbled, not minimized).
2. The roadmap call: together with #117886/#97390, the RFC points at "压缩不再阻塞/破坏会话"的
   下一代设计 — "大概率是下一版本主线" (likely the next version's mainline).
3. The thesis echo: "任何做长记忆 Agent 的团队都需要回答：压缩后哪些记录必须可重读、谁拥有裁决权" —
   the RFC's two questions restated as the industry's mandatory questions.

## The adversarial verdict (the operator's question — settled)
NOT adversarial: an automated aggregator; the RFC coverage is first-ranked + faithful; every
critical line targets the project's throughput metrics, never the study, which the radar calls
the mainline direction. Independent confirmation, dated today, of the RFC's standing in the
room — and of the bookkeeper's class-fit (the radar iterates the same compression/persistence
class across both projects).

## Work-relevance
- The reply wave's framing option: "the ecosystem's own radar says the RFC's direction is the
  mainline" — a defensible, citable external echo.
- The bookkeeper ledger revision: #160972 (1 MiB shell-hook truncation — a row in our 140-issue
  sweep; it is NOT in the 8-item kit shortlist, corrected 2026-11-28) now has a merged/fixed status
  per the radar; the next ledger pass marks it closed.
