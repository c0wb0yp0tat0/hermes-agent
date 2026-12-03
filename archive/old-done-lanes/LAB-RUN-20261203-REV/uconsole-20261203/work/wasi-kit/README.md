# The WASI deployment kit — the tailored read-restore instrument, one command

**What this is.** The instrument built for 3oltan-seo's exact asks, wrapped in the shape he
asked for: everything deployable in one command, with the deployment verified rather than
assumed. The seat declares its own kernel and architecture; the dispatcher never guesses.

## The one command

```sh
bash kit/deploy.sh user@host
```

A seat with no keys: `SSH_PASS=... bash kit/deploy.sh user@host`.

In order: the seat answers who it is → a runtime is provisioned (WasmEdge bundle, Node's
built-in WASI, a static wasm3 build, or a compile from source) → the module and the kit are
copied → the seat verifies the sha256 of both on itself → the instrument and the battery
run → a `SEAT_RECEIPT` prints.

## The tailored instrumentation (3oltan's parameters)

The read-restore probe ships with the parameters baked in:

| 3oltan's ask | in the instrument |
|---|---|
| ≥0pp at 300+ cycles, whole run | 320-cycle default, misses reported per bucket |
| falsifier: cold-detail ≥90% | `cold_detail_resolution` gate: 0.9 or the run fails |
| discriminator: miss-rate trend | the bucket table, never a pooled single rate |
| 4×–8× whole-run windows | cycle counts are part of the receipt; the window is yours |

Expected at the pinned store (`6609dac`, sha-gated `a43818a6…`), 320 cycles:

```
RECEIPT_SHA256        9e45b168282a9b97...   ALL PASS
DELTA_RECEIPT_SHA256  4fa0d60ad81ef84e...   UNCHANGED
```

A different digest means a different pin, a different cycle count, or a real finding —
check them in that order.

## The privileges

The kit runs as the ssh user you name. On the seat it writes only to that user's home
(`~/wasm`, plus a WasmEdge install under `~/.wasmedge` only when provisioning, with no
shell-profile changes). No sudo, no system-wide installs, no services, no cron. Removal
is deleting `~/wasm`.

## Run it locally without a seat

```sh
sh kit/run-read-restore.sh          # from a checkout that has the 6609dac pin
```

`kit/READ-RESTORE.md` carries the full pin instructions and the falsifiers.

## The method

`kit/WASM-METHOD.md` (shipped inside the parent repo) states the rule this kit is built on:
if a step can be done two ways and one of them is wrong on some seats, remove the step. A
module encodes a contract; a native binary encodes a machine. `kit/SPEC-v1.md` is the core
that survived every correction — rules 1–10, frozen, extensions attach.

## What it does not claim

- Under WASI there is no file locking and no subprocess: a seat reached this way runs the
  read path and the classifier, never the concurrency arm. The kit says so rather than
  scoring a narrower experiment silently.
- The browser WASI shim is untested.
