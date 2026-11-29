@kvnloo — the battery has two new seats, and one of them is not like the others.

**The matrix.**

| seat | arch | OS | python | four-arm instrument | v2 receipt | concurrency, locked / lock-removed |
|---|---|---|---|---|---|
| pve1, local | x86_64 | Linux | 3.15.2 | `9e45b168…` | `51b4a711…` | 0 / 1,280 · 1,864 / 2,000 |
| pve1's runner | x86_64 | Linux | 3.15.2 | `9e45b168…` | `51b4a711…` | 0 / 1,280 · 1,890 / 2,000 |
| p0tat0 | x86_64 | Debian 13 | 3.15.2 | `9e45b168…` | `51b4a711…` | 0 / 1,280 · 1,813 / 2,000 |
| your macOS | arm64 | macOS | 3.15.2 | `9e45b168…` | `51b4a711…` | 0 / 1,280 · 1,922 / 2,000 |
| the provider's cloud × 4 | x86_64, arm64 | Ubuntu ×2, macOS M5 Max, Windows 2025 | 3.15.2 | `9e45b168…` | `51b4a711…` | 0 / 1,280 · 1,792–1,922 / 2,000 (Linux, ARM, macOS) |
| hosted Windows | x86_64 | Windows 2025 | 3.15.2 | `9e45b168…` | `51b4a711…` | 0 / 1,280 · 1,906 / 2,000 |
| uConsole R-01 | **riscv64** | Ubuntu 22.04 | **3.10.12** | `9e45b168…` | `51b4a711…` | 0 / 1,280 · 1,389 / 1,998 |
| PocketCHIP | **armv7l** | Debian 10 | **3.15.2** (prebuilt) | `9e45b168…` | `51b4a711…` | 0 / 1,280 · 1,513 / 2,000 |
| containers ×5 | amd64, arm64 | Debian 12, Ubuntu 24.04, **Alpine/musl** | 3.15.2 | `9e45b168…` | `51b4a711…` | 0 / 1,280 · 1,781–1,891 / 2,000 |

**The RISC-V seat.** A ClockworkPi uConsole with the R-01 core: Allwinner D1, one RV64 core at 1 GHz, 1 GB of RAM, no GPU. The kit's ten files, the structural check, the v2 and the concurrency row ran on the device itself, on its own Python 3.10.12. The v2 returned the same digest as every 3.15.2 seat. That is the portability claim tested where it had the best chance to fail — a different instruction set, a different Python minor, a handheld with a gigabyte of memory.

The concurrency row behaved the same way: the locked arm lost nothing in 1,280 writes; the control lost 1,389 of the 1,998 writes it reported as committed, in twenty of twenty trials. The absolute loss differs from the x86 hosts because the core is slower. The shape does not.

**What the small machines caught.** Two defects, both real, both invisible to the four cloud OS families:

1. `RUN.sh` printed its envelope summary with a nested f-string that only Python 3.12 accepts; on 3.10 the line dies. Fixed by hoisting the expression — the printer now compiles on 3.10 and 3.15.
2. The concurrency probe defaulted its repo path to the authoring host's checkout. It takes the path explicitly now. That is the same host-bound-default lesson for the third time, and the seat that found it was the cheapest machine in the lab.

**The cloud matrix.** The provider's free monthly credit ran the **four-arm instrument**, not just the entrypoint, on four OS families — Ubuntu x86_64, Ubuntu ARM64, macOS on an M5 Max, Windows 2025 — every one `9e45b168…`, every read-API probe `CALLED-OK`. Add the five container seats, the two handhelds and the two local hosts: sixteen environments, one instrument digest, three instruction sets, two C libraries.

**The weakest silicon, the same bytes.** A second handheld, a PocketCHIP: 32-bit ARMv7, Debian 10, 512 MB. Its stock Python is 3.7.3, which cannot compile the store (the walrus operator postdates it). The answer was not a dist-upgrade — it was a prebuilt armv7 interpreter from python-build-standalone, Python 3.15.2, running on Buster without a compiler. With that in place the seat ran the whole battery: envelope `3ff6aee4…` GREEN-GREEN-GREEN-RED CONFIRMED, structural ALL PASS, v2 `51b4a711…` ALL PASS, concurrency 0 lost / 1,280 locked against 1,513 lost / 2,000 lock-removed, twenty of twenty trials. A 2016 handheld with half a gigabyte, returning the same receipts as an M5 Max.

**The falsifier fired on us — and that is the result.** The four arms first returned **FINDING** on Windows, deterministically, on two independent hosts. The stderr pointed at `os.replace` refused with `PermissionError: [WinError 5]` while a reader held the file open, and it looked exactly like a platform divergence. It was ours. The probe had replaced Hermes's write helper with a bare `os.replace` stub, while the real `atomic_replace` catches precisely those Windows contention errors, retries with jittered backoff, and falls back to an in-place rewrite. Pointing the probe at the pin's real helper turned Windows green: the concurrent arm converged 200/200. The instrument had been measuring the harness, not the store. That is what a falsifier is for — and it is why the finding never left this machine.

**WSL2 is already a contour.** The Windows machine in this lab runs a WSL2 distribution, and it has run this battery: WSL2 on a real Linux kernel, **fcntl**, Python 3.11.9 — twelve cells, **36/36**, structural **50/50**, the PC's receipts on the study branch. What the GitHub runner's service account cannot do is *see* that distribution, so the leg is not automated in CI. Evidence exists; automation does not. Only the second is open.

**The libc axis.** One more dimension, because the store's locking is where a libc would show: the same battery in containers across glibc 2.36 (Debian 12), glibc 2.39 (Ubuntu 24.04) and **musl 1.2 (Alpine 3.20)**, on both amd64 and arm64. Every leg that completed returned `51b4a711…`. A different C library is a stronger test than a different distro, and the digest did not move. And one leg ran on the host layer itself: this box is a Proxmox VE type-1 hypervisor, and the Debian container ran on the host's own kernel and Docker, not inside a guest — no hypervisor between the test and the silicon, and the same receipts.

**And a callout on what green means.** One leg of that matrix reported a successful job while producing no receipts at all: the image's own package archive had gone EOL mid-flight, the installs 404'd, and the script ran through emptily. The job was green; the evidence was absent. A green job is not a receipt. The digest is. We count only what printed one.

**A comparator, not just a battery.** The same arms can be run against two pins — the store as pinned, and a candidate repair — and the output is a delta table with a noise floor taken from repeated runs. Against itself, on every seat in this lab, every arm reads UNCHANGED; against a deliberately broken read path it reads FINDING before anyone upstream has to. That is the shape a repair should arrive in: the before, the after, and the arm that did not move.

**The field already measured these shapes.** Each arm has a published anchor, and none of them is novel: *The Compaction Cliff* ([2608.22752](https://arxiv.org/abs/2608.22752), CIKM '26) measures safety rules falling from **53% after one compaction to 10% after five** — the reason cold-detail has to run across successive boundaries, not one; *NoLiMa* ([2502.05167](https://arxiv.org/abs/2502.05167)) puts **11 of 13 models below 50% at 32K once lexical matching is removed** — the reason a verbatim-match probe is measuring the easy mode; *Source-Judged Compaction* ([2610.20927](https://arxiv.org/abs/2610.20927)) traces **83%** of failures to actions carrying a summary entry — the provenance class our stale/phantom split exists to catch; *Compress What You See* ([2609.31430](https://arxiv.org/abs/2609.31430)) puts exact recitation at **20.4 / 15.6 / 15.1%** at 4×/8×/16× — the floor a verbatim receipt must clear; and *Governance Decay* ([2606.22528](https://arxiv.org/abs/2606.22528)) shows recency eviction producing **100% rule violation** — the eviction arm our pressure test only approximates.

**The clock the receipts carry.** Two additions since the leaves above. Every run now reports **bits churned** beside its cycle count — 14,480 for the standard run, identical on all eight seats — so a 1 GHz RISC-V core and an M5 Max are compared in the work they did rather than the seconds it took. And a **null arm** (no writes, twenty reads) must show the internal clock *stop*: bytes unchanged, digest frozen; it does, on every seat. A receipt that never moves is either perfect or dead, and that arm is how we tell which. Starting all eight seats on the same second also changed nothing — the same receipt, byte for byte — which is the point: these receipts carry no wall-clock at all.

**What the instrument has not reached.** Three arms ran — sequential cycles, one writer against one reader, and a store pushed past its limit. That is not the whole terrain. Untouched: more than one concurrent writer, the consolidation path where the store rewrites entries under pressure, eviction across a long horizon, and any cache coherence beyond what the file lock already serialises. Naming the edge is part of the receipt; a battery that implies it covers everything is the failure mode, not the safeguard.

**The rule we hold ourselves to.** A fix is a candidate bug of the same class as the one it repairs. The faults worth fixing are subtle and rare — which is exactly why the repair is subtle too, and why "it is only a fix" is not a safety argument. So whatever is eventually proposed here will arrive as a narrow branch carrying the change and the tests that can falsify it, measured against the pinned store on the same arms, merged in a window rather than slipped into a stabilisation cycle. And a green run will not be offered as evidence that nothing broke: the delta receipt is the claim, not the colour of the job.

**A smaller instrument the lab grew along the way.** Building this rig raised a second question — what clock are the receipts on? — and answering it produced something reusable: the lab's host now serves **PTP as a grandmaster** (software timestamping, disciplined by NTP to about 37 µs), with a GPS receiver attached as a coarse cross-check. That receiver has no pulse-per-second line, so it measures to about two seconds and no better; that limit is measured, not assumed. The part worth borrowing is the pairing — an **external** clock for ordering events, an **internal** one (bits churned) for aging them. These receipts carry neither, by design; they carry only the deterministic rows. But a lab that wants to compare timings across machines has, in that pairing, something cheaper than a time-as-a-service subscription. Offered as a byproduct, not a claim.

**We attacked it first.** Before claiming the instrument is sound, three lanes tried to make it lie, and they succeeded three times — which is the only reason we trust it now:
- The comparator's noise floor was computed across the baseline *and* the candidate runs, so a store that failed every single read became its own noise floor and was certified **UNCHANGED**. The floor is now baseline-only, and any worse count is a regression regardless of the floor.
- The sha gate could be bypassed by pointing the instrument at a store file directly: a byte-flipped store reproduced the known-good digest exactly. The gate now runs on every path, and the store's hash is printed with the receipt.
- The instrument never called `read()`. It exercised the system-prompt snapshot only, so a store whose read path was entirely broken still showed **ALL PASS**. That gap is now its own probe, and it is the read-invoked counter: **NOT-CALLED**, **CALLED-FAILED**, **CALLED-OK**, cross-checked against the snapshot.

That last one is the direct answer to "you can't tell *read is broken* from *read isn't being called*." Now the instrument can.

**The battery ships with it.** The adversary is now part of the instrument: `kit/run-attack-battery.sh` runs the anchor plus six mutants — read-path no-op, non-idempotent read, silent entry-drop, a benign byte flip, a one-byte flip, and a broken `read()` — each with a verdict it must produce. Seven of seven caught, from a fresh clone, and green in CI on Linux, the self-hosted rig and Windows. It found four bugs in itself while being built, which is the only reason to believe it now.

**Where to run it.** The whole battery is one command: [the read-restore instrument](https://gist.github.com/c0wb0yp0tat0/07a2b461aad36aec64b1bcee114798a5) — four arms, the byte witness, the hybrid clock, and the falsifiers that prove the instrument can fail. It reproduces from a fresh clone in about a minute on a laptop, and in about fifteen on a 2016 handheld.

**The ledger.** The v2: portable — ten environments, one digest, three instruction sets, two C libraries. The envelope: reproducible — `3ff6aee4…` on every seat that ran it whole. The structural: portable — both assertions true everywhere it ran. The concurrency row: capability-tested — the lock's second witness, on x86_64 and riscv64 alike.

The point was never the count. It is that the receipt did not move when the machine changed, including onto an ISA this work had never touched.

No hurry on any of it. What is left is the fourth contour, and the write-gate review's two open sites.

*Prepared with Hermes and reviewed by @c0wb0yp0tat0 before posting.*
