# Draft — reply for 3oltan-seo's one-command ask (STAGED, not posted)

> The ask was "everything deployable in one command". We built it and then broke it against nine
> machines, which is where the useful part came from.

**What "one command" turned out to require**

`bash kit/deploy.sh user@host` — no flags, no architecture argument. The seat answers three
questions the dispatcher cannot answer for it:

1. **What platform are you?** `uname -s` and `uname -m`, not an assumption. Git Bash reports
   `MINGW64` and needs the PE build plus `.exe`; Darwin cannot execute a Linux ELF at all.
2. **What runtime can you actually run?** WasmEdge where the vendor ships a bundle for that platform,
   Node's built-in WASI where Node exists (no install, no network), wasm3 where neither does, a
   source build where only a C compiler exists. First one that executes wins.
3. **Do the bytes match?** sha256 verified *on the seat* before execution, receipt printed *by the
   seat*. A dispatcher cannot certify what it cannot see.

**The failures this surfaced — and why they matter to you**

Nine seats across five platform classes turned twelve latent assumptions into visible failures in a
couple of hours. The dominant one is not a runtime problem at all; it is a **namespace** problem:

- Git Bash speaks `/d/a/repo`; native `python.exe` speaks `D:\a\repo`. Hand the first to the second
  and you get `rc=2 can't open file` — which reads as *a missing script*, not *a path in the wrong
  dialect*.
- `shlex.split(cmd)` uses POSIX rules and eats the backslashes in `C:\Users\...`, so the command line
  becomes a path that never existed. Fix: `shlex.split(cmd, posix=(os.name != "nt"))`.
- `mktemp -d` returns `/tmp/...`; native Python reads that as `\tmp\...` on the current drive, so a
  file is written in one namespace and read from the other. Fix: keep scratch inside the repo.
- Windows is **two seats**, native and WSL2, with different userlands. Passing one and asserting the
  other is a half-true portability claim.

Every one of those produces the same misleading symptom: *file not found* or *no output*, never
*wrong namespace*. If a Windows leg has been chasing a phantom missing file, that is the shape of it.

**What we will not claim**

WasmEdge gives no file locking and no subprocess under WASI, so a seat reached this way runs the
classifier and the read path, never the concurrency arm. A browser reaches the same place only
through a WASI shim (`browser_wasi_shim`/`jco`), and we have not measured that leg. And a green CI
conclusion is not a receipt: we verify the receipt text, because a leg can "succeed" while every
command inside it printed `not found`.

**Status, today**

Nine seats: Linux x86-64/arm64, macOS, armv7 (PocketCHIP), riscv64 (uConsole), WSL2 — passing the
same module (`6788b9f5…`) with the same five-case table. Native Windows is down to one known defect
and is being measured now. Receipts per seat, not adjectives.
