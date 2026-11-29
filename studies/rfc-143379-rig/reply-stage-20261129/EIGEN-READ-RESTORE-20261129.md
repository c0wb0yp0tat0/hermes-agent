# EIGEN — why the project is named the Read-Restore Eigenvector Bookkeeper (2026-11-29)

The name was not decoration. It is the measurement, stated in linear algebra. This note makes the mapping
explicit, because a metaphor that predicts nothing is a slogan and a metaphor that predicts a number is an
instrument.

## The transform

Define **R**, the read-restore operator, acting on a state vector *v* (the store's entries and their bytes):

```
R(v) = the state after a full read-then-write cycle
```

Any state decomposes into what R leaves alone and what R moves:

```
R(v) = λ·u  +  residual
        ↑      ↑
     eigenvector  everything the transform perturbs
```

- **u** — the direction R cannot budge (the globe's axis, the arrow in the painting).
- **λ** — how much that direction is scaled. `λ = 1` means *survives unchanged*; `λ < 1` means decay (loss);
  `λ > 1` means growth (duplication).
- **residual** — the part that moves. In our instrument this is exactly `misses + stale_reads + phantom_reads`.

## The mapping, term by term

| Linear algebra | The instrument | Measured value today |
|---|---|---|
| **eigenvector u** | the state that comes back byte-identical across a read-restore cycle | exists — the 14,480-bit fixed point |
| **eigenvalue λ = 1** | lossless restore: bytes and digest frozen | `null_arm.stable = true`, on every seat |
| **λ < 1 (decay)** | lossy compaction, dropped entries (the `SKILL_PRUNED` class) | 0 on the honest store; the droppingK mutant produces it |
| **λ > 1 (growth)** | duplication: phantom reads, replay | 0 on the honest store; mutants produce it |
| **residual** | `misses + stale + phantom` — the off-axis part | 0 of 320 cycles on every seat |
| **spectral gap** `1 − λ` | decay per cycle — one number for "how lossy is this system" | 0 for the pin; to be reported for any candidate |

## Resonance — the bridge, not the door

The Millennium Bridge did not fail because of a weak part. It failed because the crowd's cadence **matched an
eigenfrequency of the structure**, and 80,000 small pushes arrived in phase. That is a resonance, and it is the
correct model for our concurrency arm: the lock-removed path does not degrade gracefully — it **loses 89–97% of
committed writes** once writers and readers run at the same cadence.

So the concurrency probe is a **resonance test**, not a stress test: it drives the system at its own rhythm and
measures the amplitude. The locked arm has damping (the spectral gap stays 0); the unlocked arm has none, and the
amplitude grows without bound until writes are lost.

## What this buys, concretely

1. **One number per system**: report **λ** (and the gap `1 − λ`) beside the digest. A digest says *what* the state
   is; λ says *how much of it survives the thing we do to it*.
2. **A decomposition, not a verdict**: `residual = misses + stale + phantom` splits the loss into *missing*,
   *stale* and *phantom* — three different failure mechanisms that a single "FINDING" hides.
3. **The right word for the concurrency result**: resonance. A system that fails only at its own cadence is not
   fragile everywhere; it is undamped at one frequency, and that is a far more useful statement.

## The honest limit

This is a **classical** eigen-decomposition of a finite state under a deterministic map, not a quantum one. There
is no superposition of states, no interference, no measurement back-action beyond the file-lock’s own semantics.
The name earns its keep because it predicts the three numbers above — λ, the residual split, and the resonance
condition — and any one of them can be wrong.

## Next measurement (small)

Add `lambda_restore` to the instrument's side file: the fraction of the state's bits preserved across one cycle
(`bits_after / bits_before`, with the honest store expected to give exactly 1.000). Then the spectral gap is a
published number per seat, not a metaphor.
