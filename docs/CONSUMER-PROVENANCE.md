# Earning kernel-executed provenance from outside

Notes from a consumer driving ARK 3.2.0 over MCP. Everything below was observed, not
inferred; `tools/probes/earned_provenance.py` reproduces it and returns non-zero if the
property fails.

## The observation

`validate-ceg --strict-provenance` reports `kernel_executed_support_edges`. Getting that
number above zero from outside the kernel takes four steps:

1. **Run a computing tool.** `academic_recompute_statistics` (MCP) records one row in
   `kernel_executions` with `execution_id` of the form `kexec-<24 hex>`, derived from
   `(tool_name, kernel_version, verification_scope, consistent, executed_at,
   inputs_sha256, outputs_sha256)` and signed with an HMAC.
2. **Bind an artifact to that execution.** Use a bindable kind — `quantitative_audit`
   for the quantitative tools (`academic_recompute_statistics`, `academic_check_percentage`,
   `academic_table_forensics`) or `evidence_receipt` for the bibliographic ones
   (`academic_verify_source`, `academic_retraction_watch`). Any other kind is refused:
   *"Kernel execution binding unsupported for artifact kind …"*.
3. **Omit the payload.** This is the part that surprised us. Supplying a payload — even
   `canonical_payload_from_execution(...)` reconstructed from the very row — is refused
   as *"Execution receipt tamper/mismatch: supplied payload does not match canonical
   kernel execution payload"*. If the payload is omitted, the kernel writes its own.
4. **Support a claim with it**, then validate with `strict_provenance: true`.

Result on a fresh ledger: `artifact_execution_bindings` 1, `provenance_tier:
kernel_executed`, `binding_hmac` recorded, and
`kernel_executed_support_edges: 1` with `external_unverified_support_edges: 0`.

## Key scope: integrity is not authenticity

The probes default to a **public demo key** (the byte `0xaa` repeated to 64 hex
characters) so the recipe is reproducible. Strict validation under that key proves
store-local integrity: the receipt is internally consistent and was minted by a kernel
holding that key. It does **not** prove who ran the computation — anyone with this
repository can mint the same class of receipt.

For authenticity, set `ARK_EXECUTION_KEY_HEX` to a private per-run 64-hex value before
running `tools/probes/earned_provenance.py` or `tools/emit_claim.py`, and keep it: the
same key is required to re-validate the persistent receipts later. Both scripts record
`key_scope` and a `key_fingerprint` (a SHA-256 prefix of the key, never the key itself)
in `earned.json` / `claim.json`, so a receipt says which regime produced it.

## Why it is a good design

The execution id is derived, the row is append-only and HMAC-signed, and the payload is
written by the kernel rather than supplied by the caller. Provenance cannot be asserted
or borrowed; it has to be produced. The tamper check is what makes that true, and it is
strict enough that a faithful reconstruction still fails — the caller cannot know the
canonical form well enough to fake it.

## Three edges worth knowing

- A file-backed ledger needs `ARK_EXECUTION_KEY_HEX` (64 hex characters); without it the
  kernel refuses to mint persistent execution receipts. The probe's default is the public
  demo key, so a strict-valid result under it is integrity evidence, not authenticity
  evidence (see "Key scope" above).
- MCP `db_path` is **workspace-confined**: a ledger outside the workspace root is refused with *"Path escapes workspace root"*, which is what a CI probe hits the moment it uses the system temp directory.
- `validate-ceg --strict-provenance` on an **empty** ledger returns `valid: true` with
  zero edges — the gate is vacuous when there is nothing to check, so a green result
  only means something once claims exist.
