# PRE-REGISTRATION ERRATUM — one transcription typo, corrected before any verdict

Sealed pre-registration (`PRE-REGISTRATION.json`, sha `1d83a360…`, sealed 2026-12-03T17:42:10Z
before any run) carried this `expected.entrypoint.store_sha256` value:

```
a43818a689e3f48e2b42ae784e309aa5ce324e662a5a93f5a894c8ac7f43d9f5
```

That is a transcription typo made while writing the REV pre-registration. The correct pinned
store hash — the one in the original plan's own pre-registration
(`../LAB-RUN-20261203/PRE-REGISTRATION.json`), in the kit's own `EXPECTED_SHA256`, and in the
actual `6609dac:tools/memory_tool_store.py` bytes — is:

```
a43818a69ce7dad506f680e8701d7e4e665c73d853b0b4bd2776fa0747a1586a
```

The measured entrypoint and contour receipts both printed this store hash and both matched
their pre-registered receipts (`51b4a711…`, `9e45b168…`/`4fa0d60a…`). The typo is in the
expectation file, not in a measured byte. This erratum is filed rather than silently editing
the sealed JSON, and the composition check records the store row against this erratum and the
kit gate.

Everything else in `PRE-REGISTRATION.json` is unchanged. No expectation was relaxed after a
result; this is the one field that was wrong on its face before the run, and the run's own
`STORE_SHA256: a43818a69ce7…` line is the receipt that exposed it.