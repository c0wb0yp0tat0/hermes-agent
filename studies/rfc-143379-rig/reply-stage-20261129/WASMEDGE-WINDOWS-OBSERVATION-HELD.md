# WasmEdge on Windows: our divergence maps to an open upstream bug (save for later)

**Status:** do not file yet. This is a held observation with a reproduction candidate, not a report.

## What we saw

Running the same WASI module (`scorer.wasm`, 92,428 bytes, sha `6788b9f5…`) on nine seats:

- `wasmedge` on Linux x86-64/arm64 → `CASE-TABLE-PASS`
- `wasm3` on armv7, riscv64, Windows PE, Node's WASI → `CASE-TABLE-PASS`
- `wasmedge.exe` (0.18.1, `WasmEdge-0.18.1-windows-msvc.zip`) on Windows → **`CASE-TABLE-FAIL`**

The module reads a transcript on stdin and writes `ENFORCE` or `PASS` on stdout. Under WasmEdge on
Windows it produced decisions that disagreed with every other runtime on the same bytes.

## Why it may not be our bug

`WasmEdge/WasmEdge#5564` — *"bug(wasi): poll_oneoff inverts FIONREAD return-value check across
Linux, macOS, and Windows, corrupting event.fd_readwrite.nbytes"* — filed 2026-11-11, **still open**.

Summary from the issue: in `Poller::wait`, the check on `ioctl(FIONREAD)` (POSIX) and
`ioctlsocket(FIONREAD)` (Winsock) is inverted — it tests `Res == 0` where it should test
`Res != 0`. Because both return `0` on success:

- on success, `UnknownNBytes` is set and `nbytes` is overwritten with `1`, discarding the real count;
- on failure, `nbytes` gets `0` instead of the intended `1` fallback.

That is the stdin readiness path. A CLI that consumes a transcript from stdin is exactly the caller
affected.

## What a report would need (the bone, when we want to throw it)

1. The minimal module — ours is 92 KB of C, no dependencies, deterministic output.
2. A three-way matrix on the *same* Windows host: `wasmedge.exe`, `wasm3-windows-x86_64.exe`, and
   `node-wasi-runner.mjs`. We already have all three binaries.
3. The same input on Linux under `wasmedge` to show the divergence is platform-conditional rather
   than module-specific.
4. Whether the module's reads are large enough to hit `FIONREAD` at all — if they are small,
   `nbytes` corruption may not be the mechanism and the divergence needs a different explanation.

Point 4 is the honest caveat: we have not yet shown *the mechanism* connects to our symptom, only that
an open stdin-path bug exists in the runtime we saw disagree. Saying that plainly is what makes the
report credible rather than a drive-by.
