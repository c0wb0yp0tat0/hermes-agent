# THE HERMES-ON-WASM FRINGE CASE — deep dive, cited (2026-11-29)

Someone ported **this** Hermes Agent to WebAssembly in May 2026, two ways, and published benchmarks. The
author is Yev Barkalov (@yevbar) at **hdresearch**, writing on the Vers engineering blog.

## The primary sources (all verified this session)

| Source | What it is | Verified |
|---|---|---|
| https://vers.sh/blog/hermes-wasm | "Bringing Hermes to WebAssembly" — the write-up, benchmarks, takeaways | fetched, full text |
| https://github.com/hdresearch/hermes-pywasm | pywasm port: `hermes_agent.wasm`, 26 MB, built with **py2wasm** | repo read; last commit `c06836c` (2026-05-06), 2 stars |
| https://github.com/hdresearch/hermes-pyodide | the Pyodide (browser) port | linked from the blog |
| https://github.com/NousResearch/hermes-agent/issues/94363 | kvnloo's **Hermes Mesh** RFC — "Tier 2: lightweight WASI worker, deny-by-default WebAssembly" | search hit, open |

## What they built

**Two architectures**, both running the Python agent:

1. **Pyodide** — the full agent in a browser tab; Python interpreted by a WASM CPython. Cold start 2–5 s.
2. **py2wasm** — the agent *compiled* to a 26 MB WASI binary with Wasmer's py2wasm. Cold start **110 ms**.

**The split-brain design is the interesting part:** the Wasm binary is the *brain* (prompt, loop, context, local
tools), and a host process is the *body* (LLM API calls, remote tool dispatch, **API keys**). They talk JSON over
stdin/stdout. The API key never enters the sandbox. That is a security boundary we can cite directly.

**What runs inside the sandbox:** exactly two local tools — **`memory`** (bounded curated memory: add, replace,
remove, read, with char limits) and `todo`. Everything with I/O is delegated to the host.

## Their numbers (M4, API responses mocked)

| Metric | Native Python | Pyodide | pywasm (WASI) |
|---|---|---|---|
| Cold start | 750 ms | 2–5 s | **110 ms** |
| Single turn | 840 ms | ~850 ms | **100 ms** |
| 20-turn conversation | 3,280 ms | ~3,300 ms | **110 ms** |
| 50 parallel agents | 4,566 ms | n/a | **611 ms** (wasmtime) |
| Worker pool | 9 q/s | n/a | **81 q/s** |
| Deployment size | 733 MB | ~20 MB + packages | **26 MB**, 0 pip packages |

## Their limitation table — read it as our problem statement

No `sqlite3` in WASI → **no session DB**; no streaming; no `pydantic`; JSON config only; two local tools;
rough token counting. Their own encoding of what does not survive the sandbox is, almost line for line, the
substrate question the Doc-Chain RFC asks — **what must a memory layer guarantee when the environment cannot
provide a database, threads, or a full stdlib?**

## Why this matters to us (three concrete hooks)

1. **Proof the read path is WASI-compatible.** Their `memory` tool runs inside the sandbox: add/replace/remove/
   read with char limits. Our instrument measures precisely that path's fidelity — and we can run it against
   their wasm binary.
2. **Their limits are our RFC's evidence.** "No sqlite3 in WASI" is the strongest external argument for a
   substrate that does not assume a database. Cite it; don't paraphrase it.
3. **The Mesh RFC already plans the consumer.** kvnloo's `#94363` Tier 2 is a deny-by-default WASI worker. This
   port is the existence proof that the worker can host the agent's memory, not just its tools.

## The invitation (draft — word-gated, nothing posts)

> Saw the pywasm port — the brain/body split with the key never entering the sandbox is the right shape, and the
> 110 ms cold start is not nothing. We've been measuring the one piece that lives entirely inside your sandbox:
> the memory tool's read path. Our instrument runs add/read/remove cycles with an independent byte-level witness
> and reports misses, stale reads and phantom reads as numbers, plus a round-trip arm (every write read back, every
> read proven non-disturbing) and a second, independently written reader as a diversity check. It runs on sixteen
> seats from a 1 GHz RISC-V handheld to an M5 Max, and in WASI it would run with `STORE_FILE` + a preopened dir.
> If you still have `hermes_agent.wasm` around, we'd like to run it and send the receipt — and if the read path
> holds, that's a result worth having in the open. No ask beyond that.

**Why this invitation and not a generic one:** it offers an instrument and a receipt, names their architecture
specifically, and asks for nothing but a run. It also respects their design: the memory tool is the one place our
work and theirs overlap exactly.
