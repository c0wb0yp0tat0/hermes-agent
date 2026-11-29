# readcheck — the claim, as something you can run

**What it is.** A 40-line C program compiled to WASI. It reads a run's log on stdin and decides
whether the two receipts match the pinned expectations for the read-restore instrument.

**Why it exists.** A claim about a hash should not require trusting the tooling that produced it. This
is a second implementation of the same decision, in a different language, on a different runtime, so
you can check our number without running our Python, our shell, or our kit.

**Run it.**

```sh
node readcheck.wasm < run.log        # any WASI runtime: wasmedge, wasm3, node
```

```
PASS                          both digests match
FAIL main_receipt_mismatch    the store receipt differs
FAIL delta_receipt_mismatch   the identity-control receipt differs
FAIL main_and_delta_mismatch  both differ
UNREADABLE                    the input was not a receipt
```

**The pinned expectations.**

```
RECEIPT_SHA256        9e45b168282a9b97ccb5797373bff97230200348ebbce0321307c6f62735c462
DELTA_RECEIPT_SHA256  4fa0d60ad81ef84e46cde5e121437f2ddfe0339c42a3df9ef884d82490057131
```

These are what the instrument prints on the `#141876` branch and again after the echo removal. If your
run prints different digests, `readcheck` says which one differs, and the next question is whether
your pin or your cycle count differs from ours.

**What it does not do.** It does not run the store, and it does not prove the store is correct. It
proves only that a given run printed the expected digests. That is a smaller claim than the instrument
makes, and it is stated here so nobody mistakes one for the other.

**Provenance.** Same rule as `probes/read-restore-cycle-probe.py` in the source repository, written
independently in C for this check. Built with wasi-sdk; verified under WasmEdge, wasm3 and Node's WASI
on the same log, and verified to report a failure when a digest is altered.
