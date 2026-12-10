# SEAT LEDGER — LAB-RUN-20261203-REV (2026-12-03, one bench day)

| seat | standing | what may be claimed |
|---|---|---|
| pve1 (host `pve`, x86-64, Linux 7.0.14-16-pve, Python 3.13.5) | **MEASURED TODAY** | every phase-1 receipt in `cold/` + `work/`; three WASI transports in `wasi/pve1/`; sealed re-run; kernel and internal evidence rows; kvnloo branch suite and read-cut suite on this host |
| uConsole R01 (`cpi@192.168.1.202`, riscv64, Ubuntu 22.04.5 LTS, Python 3.10.12, one core) | **MEASURED TODAY** | phase-1 receipts in `uconsole-20261203/`; wasm3 WASI leg in `wasi/uconsole/`; deterministic ts-free seat receipt `d20e648f…`; its battery `1d3c0dbf` stays prior, not re-run |
| PocketCHIP @ 192.168.1.203 (moved from .243) | **PENDING** | N1 battery, N3 gate third contour, N4 pilot envelope; no command issued; prior `.243` receipts stay historical |
| Fleet — nine seats (pve1, uConsole, PocketCHIP, Chuwi, Dell G15, node #5/#8, Bmax B1, Legion, Windows Desktop) | **DOCUMENTED, NOT RE-RUN TODAY** | `EVIDENCE.md`: WasmEdge / wasm3 / Node built-in WASI; 27 seat-runs, zero failures; runs `46254741793`, `46254791765`, `46254797965`; a record check, not a measurement by this run |
| `k-recency-gate-kit` repo | **ABSENT** on this host | the staged `GATE-KIT-20261130` is the instrument; no claim about a repo that is not present |

Reachability: uConsole ping 3/3, SSH OK before any run (`uconsole-20261203/REACHABILITY.txt`).
A cell moves only on bytes measured on that seat. A pending seat is a standing, not a defect.
Reproductions are integrity checks, not independent measurements.