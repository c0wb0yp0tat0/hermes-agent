# Cross-collaboration drafts — NOT POSTED, word-gated (2026-11-29)

Rule: each draft states the shared failure class in one sentence, offers the instrument as a runnable command
with a receipt, names what would change for them, and never asks them to adopt our RFC.

## Draft 1 — for #147634 (Ashutosh2M, "settle work fenced unknown — a cross-subsystem interrupted-work ledger")

> Your ledger and our instrument are measuring the same thing from opposite ends. You're describing the record
> an interrupted subsystem should leave behind; we built the reader that can tell whether that record is
> faithful.
>
> Concretely: a small probe that runs a store through four arms — sequential, concurrent writer, memory pressure,
> and a null arm — with an independent byte-level witness that re-reads the raw source and compares it to what
> the store claims. It reports misses, rollbacks, stale reads and phantom reads as numbers, and it carries a
> comparator that distinguishes a real fix from noise (per-arm delta against a measured noise floor).
>
> It is one command, it runs in about a minute on a laptop, and the falsifiers are included — a store whose read
> path is a no-op must produce a FINDING, and one whose read is not idempotent must break the null arm. If either
> still passes, the instrument is broken and we want to know.
>
> What it would give your ledger: a way to show a fenced-unknown entry is *load-bearing* rather than
> decorative — the difference between a record nobody reads and a record that catches a regression.
>
> If it's useful, take it; if your ledger needs a different shape of witness, tell us what it should assert and
> we'll try to build that arm.

## Draft 2 — for #85106 (Vocllum, citation annotations across retrieval paths)

> The part of citation work that bites us is the same part you're naming: after content is compacted or
> re-indexed, a citation has to survive the trip or it isn't a citation, it's a memory of one.
>
> We built a small witness for exactly that property: an independent re-read of the raw source compared
> byte-for-byte against what the retrieval layer claims it served. When they disagree it reports stale reads and
> phantom reads as counts, not as impressions. It is deliberately dumb — it knows nothing about your schema, only
> about the bytes that went in and the bytes that came out.
>
> If a normalized annotation format lands, that witness is the cheap way to prove it held across compaction,
> across backends, and across a musl/glibc or amd64/arm64 boundary without trusting any of them.

## Draft 3 — for #112734 (kvnloo, revisioned state + critical-path telemetry)

> Your telemetry ask and our clock ask are the same ask: a state revision is only meaningful if the time base
> that stamps it is subsystem-neutral. We landed on **bits churned** rather than seconds — 14,480 bits for the
> standard run, identical across eight machines from a 1 GHz RISC-V handheld to an M5 Max, while wall time spans
> 0.12 s to 17.1 s. The receipt is identical because the clock is the work, not the wall.
>
> If that is useful for critical-path telemetry, the probe and the comparator are in the same kit, and the null
> arm proves the clock stops when nothing is written — which is how you tell a quiet system from a dead one.

---

**Status:** all three are drafts in this drop. Nothing posts without the operator's word, and each would go
through the usual check: does it name the shared class, offer work, and ask for nothing?
