# WORKER-RED V1 — adversarial re-test of the posted reply's arm claims (RFC #143379)

**Date:** 2026-11-28
**Scope:** posted reply `RFC-REPLY-STAGED-CONCLUSION-20261128.md` (c0wb0yp0tat0's stage
→ post; the reply comment 7236254022) vs the record in the drop and the repo branch
`study/rfc-143379-rig-20261105`.
**Record read:** the staged reply; kvnloo's review comment 7236460716 (08:15Z,
`kvnloo-20261128-0815.md`); kvnloo's re-run offer 7211318206; kvnloo's pre-run 7210367328;
the prediction `PREDICTION-KVNLOO-6609DAC-ROWS.md`; the phase-1 kit (PILOT-KIT-PHASE1/ — byte-identical
to `studies/rfc-143379-rig/sanity-20261128/instruments/kit/`); the kit receipts (envelope
`receipt.json` sha256 `3ff6aee4…fba9`; `STRUCTURAL-LOCK-RECEIPT-20261127.json`);
the verification doc `05-VERIFICATION.md` and matrix `06-MATRIX.md` in the repo kit.

---

## 1. Strikes table (claim | evidence | disposition)

| # | Claim (reply) | Evidence (file + line/base) | Disposition |
|---|---|---|---|
| S1 | "The prediction for these rows is written and hashed (`337e87d1…e0e7`), and it commits before the cold run." | The prediction file exists only in the drop (1,316 B); it is not in the read kit gist `28594f78…`, the child gist `577535cd…`, or the instruments-kit gist `ca147f38…` (kvnloo's own comment 7236460716: "I can't find the prediction… it isn't in the read kit, the child or the instruments kit"). The drop is not a git repo, so no commit exists. **Hash mismatch:** the file's bytes hash to `d2016cc0354cb9cf430c15f163e92c66911b8ec5b82192d087b3735e4e9f6209`, not the cited `337e87d1e169b313b387fd6f6c6472a059b4098c474ad760993271549f39e0e7` (which is the hash printed *inside* the file — the file's own self-description is stale). | FAIL — the ordering claim is unverifiable; the follow-up must publish the prediction file with a fresh sha256 that matches the bytes. |
| S2 | "The kit's arm is the a9c65dc4 combined store, not 6609dac" (held-open arm). | `STRUCTURAL-LOCK-CHECK-20261127.py` hard-codes `PIN = "a9c65dc43db9000e8b6e238b50916aa6fa32ff08"` (script line 15; `git rev-parse` confirms the commit exists and is an ancestor of 6609dac only via the `fix/restore-read-action` branch, not a parent of the artifact). Kit `memory_tool_store.py` = 56,185 B, sha256 `5d9e6632eb1f562a2d08bf5d4b87e9e78735066383b245ca2f4bf5bcb9de9b70` (the combined store). #141876's file at `6609dac` = 48,459 B, file sha256 `a43818a69ce7dad506f680e8701d7e4e665c73d853b0b4bd2776fa0747a1586a` (git blob sha `22c51a51…` — the reply's row caption cites a43818a6…1586a correctly). The kit README states "the store is the a9c65dc4 combined store, not #141876's file". | **Disclosure correct — no strike here.** Strike is on the follow-up: the reply never ties the 6609dac rows to a store-identity-checked entrypoint, and the kit cannot point at 6609dac as staged (see S4). |
| S3 | "One command, runnable on any contour" (kit; the phase-1 envelope). | `RUN.sh` is genuinely one command (`sh RUN.sh`) and is the envelope receipt generator; `receipt.json` sha256 = `3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9` (verified, matches the kit README's reference). BUT the scripts hard-code host paths: `STRUCTURAL-LOCK-CHECK-20261127.py` line 13 `KIT = Path("/root/workspace/drop/rfc143379-20261125-reply-stage/PILOT-KIT-PHASE1")`, line 14 `REPO = Path("/root/workspace/repos/hermes-agent")`; `stall_probe.py` line 24 `REPO = os.environ.get("PROBE_REPO", "/root/workspace/repos/hermes-agent")`, line 25 `PIN = "a9c65dc4…"` — verified in both the staged kit and the repo kit (byte-identical copies). The structural check is not executable (mode 0644). The 03-KIT-README's "run it anywhere with python3… your contour, your call" is contradicted by the code. | FAIL — "any contour" unsupported as staged; the follow-up must disclose the path/checkout requirement and the exact one-command invocations (or path-parameterize). |
| S4 | "The read is restored and verified on three contours" + the 6609dac rows "0/1,028 real, 0/6,566 nulled" (kvnloo 7211318206). | Rows table in kvnloo's comment 7211318206 (and 7236460716): `0/1,028 real, 0/6,566 nulled`, `50/50 + 50/50 complete`, `refused 50/50 vs acquired 50/50`; store sha256 `a43818a6…1586a` at `6609dac` — verified by `git show 6609dac:tools/memory_tool_store.py` (48,459 B, sha256 `a43818a6…1586a`). The rows' numbers are kvnloo's own re-run, and the reply's matrix item 1 cites "@kvnloo 7211318206". | SUPPORT — no strike on the row numbers. Strike on the PRE-REGISTRATION framing: the prediction (337e87d1) is not published (S1), so the "commits before the cold run" clause is false as a matter of the record; the reply's own 05-VERIFICATION.md lists "Commit the prediction … the only pending PUBLIC write". |
| S5 | Correction's scope (reply line 34): "The earlier run loaded the combined store, not #141876's file, and had no committed prediction. The first pass on the combined store still stands as combined-store evidence: 1,031 reads, 6,127 nulled, zero non-prefix." | Matches the deep assessment (KVNLOO-REPLY-DEEP-ASSESS-20261128.md lines 3, 32–44) and the kit README ("the store is the a9c65dc4 combined store, not #141876's file"). The correction is accurate and correctly scoped to the combined-store run. | SUPPORT — no strike. But the correction does NOT retract or re-present the prediction commit claim: it concedes "had no committed prediction" only about the earlier run; the headline "written and hashed (337e87d1…e0e7)… commits before the cold run" (matrix item 10) remains unverifiable. |
| S6 | Revision-5 envelope: "Receipt `fbefb4ac…e16`; the prediction `08103259…` committed first" + matrix item 12. | No file, gist link, or commit ever contains `fbefb4ac…e16` or `08103259…` in the drop; the staged kit contains only the phase-1 envelope receipt (`3ff6aee4…fba9`). The child's 02-THE-CHILD.md attributes `fbefb4ac…e16`/`08103259…` to "probe revision 5" with "three hundred fresh runs per row" — that envelope does not exist in the staged kit. | FAIL — same failure class as S1: hashes cited but unpublished, "committed before the first run" asserted, not evidenced. |
| S7 | Kit claim "The phase-1 kit receipt: `3ff6aee4…fba9`, three cold confirmations" (child 02-THE-CHILD.md line 51). | `3ff6aee4…fba9` = the staged `receipt.json` sha256 (verified: 1,029 B). "Three cold confirmations" is asserted in the child, not staged in the kit (the kit ships one envelope receipt). | PARTIAL — the hash is real; the "three cold confirmations" count is not evidenced in the staged kit. |
| S8 | "The prototype reads six invoked, zero failed" (matrix item 11: "read-invoked works as a counter | PASS (prototype) | 6 invoked / 0 failed"). | The staged kit contains no read-invoked probe (only `stall_probe.py`, `STRUCTURAL-LOCK-CHECK-20261127.py`, `c4_doc_probe.py` — the last being the C4 doc-semantics probe, whose receipt has `FIRST_SURVIVED`/`SECOND_SURVIVED` and `CLASS`, not an invoked counter). | FAIL as staged — the prototype claim is asserted, not evidenced in the record. |
| S9 | "One live echo remains: the remove-success confirmation quotes the matched raw entry text. Reproduced on the fixed store. E7 closes it." (matrix item 7) | The staged kit has no remove-success echo probe; `c4_doc_probe.py` covers two-add doc semantics (replace-arm vs append-arm). The E7 removal-echo finding is asserted in the reply and the child, with no probe output staged in the kit. | PARTIAL — the claim is consistent with the child's edits, but the evidence is not staged in the follow-up kit; the follow-up must publish or retract. |
| S10 | Structural rows "deterministic" (reply limits clause: "the structural rows are deterministic"). | The assertions (`held_open_all_block: true`, `control_not_blocked_when_unheld: true`) are deterministic and verified. The `natural_observation` counts (inside_attempts, blocked_inside, reads, writes) are scheduling-dependent — the staged receipt reports `18516/15534/2155/2177`, the repo kit copy reports `18766/15724/2108/2140` for otherwise-identical code. The receipt's sha256 therefore changes every run (`0eb0ee5b…` now vs a different hash on the repo copy). | PARTIAL — deterministic for the assertions only; the counts change the receipt hash, which is exactly why the reply's proposed fix (hashed receipt = deterministic rows only; counts in an unhashed side file) is the right shape and must be stated explicitly as the correction. |
| S11 | "The kit is the same one @3oltan-seo ran" | The staged kit files are byte-identical to `studies/rfc-143379-rig/sanity-20261128/instruments/kit/` (all seven files except `STRUCTURAL-LOCK-RECEIPT-20261127.json`, which differs only in the scheduling counts). | SUPPORT — the kit identity claim is true; the "one command" and "any contour" qualifiers are not (S3). |

---

## 2. The strongest counter-case

The reply's central offer to kvnloo is: *the 6609dac rows are pre-registered — the prediction
(337e87d1…e0e7) is written and hashed, it commits before the cold run, and a match is the landed
step.* The record falsifies that as a matter of evidence, in three places:

1. **The prediction was never published, and never committed.** It exists only in the drop.
   `PREDICTION-KVNLOO-6609DAC-ROWS.md` is not in any gist or repo referenced by the reply, and the
   drop is not a git repository (no commit exists). The reply's own 05-VERIFICATION.md lists the
   prediction commit as "the only pending PUBLIC write". So "commits before the cold run" is
   unfulfilled: the cold run (kvnloo's, comment 7236460716) happened without a committed
   prediction, and the 6609dac rows are therefore "unregistered" in the exact sense kvnloo
   named (his comment 7211318206: "That's spec (1) on #141876's own code… unregistered until the
   prediction commits and the cold re-run posts its hash").
2. **The cited hash does not match the file.** The file's bytes hash to `d2016cc0354cb9cf430c15f163e92c66911b8ec5b82192d087b3735e4e9f6209`;
   the reply's `337e87d1…e0e7` is the hash printed *inside* the file, i.e., the file's own
   self-description is stale (the file was re-staged after the hash was written). A cold reader
   who hashes the file gets `d2016cc0…`, which does not equal the cited value — so the hash
   comparison, the reply's own verification mechanism, fails even when the file is found.
3. **The kit that the reply deploys as "the same one @3oltan-seo ran" cannot reproduce the
   6609dac rows.** The kit is byte-identical to the repo kit, but its scripts hard-code
   `/root/workspace/...` paths and the pin `a9c65dc43db9000e8b6e238b50916aa6fa32ff08`; the
   structural check is not executable (0644). "One command, runnable on any contour" fails as
   staged, and the kit has no 6609dac entrypoint — the store identity check the follow-up
   promised is absent.

The two catches kvnloo raised are confirmed by the record, not merely by assertion: the
prediction is not findable in the gists and the kit's arm is the combined a9c65dc4 store, not the
6609dac file. The reply's strongest claims (pre-registered rows; a runnable, any-contour kit;
verified rows) each rest on one of these three unverifiable ingredients. The correction's scope
is accurate (earlier run = combined store, no committed prediction), which is precisely why the
reply's headline claims outside that scope overstate the record.

---

## 3. Must-say list for the follow-up comment (what kvnloo needs to see, exactly)

1. **Publish the prediction with a fresh, matching sha256.** The staged file hashes to
   `d2016cc0354cb9cf430c15f163e92c66911b8ec5b82192d087b3735e4e9f6209`, not `337e87d1…e0e7`; the
   internal hash line is stale. Publish the file and its sha256, and say plainly that the cited
   hash did not match the file as staged. Nothing else can count as pre-registration until this
   is published.
2. **The two-option choice, one line each:** either (a) we post a corrected 6609dac entrypoint
   with the store identity check (file sha `a43818a6…1586a`), the hashed receipt = the four
   deterministic rows (held-open blocked n/n, unheld control acquired, non-prefix reads = 0
   bool, disk complete n/n), and the scheduling counts in a separate unhashed side file; or
   (b) we make those two changes, post the diff, and run only after your OK. This is the shape
   kvnloo already proposed; adopt it verbatim.
3. **The kit arm, stated plumb:** the structural check that produced the 18,516/15,534/2,155/2,177
   natural observation ran the `a9c65dc4` combined store (hard-coded PIN; kit
   `memory_tool_store.py` 56,185 B, sha256 `5d9e6632…`; the 6609dac file is 48,459 B,
   sha256 `a43818a6…1586a`). The rows you re-ran are the registered 6609dac rows on the real
   file (sha256 `a43818a6…1586a`, py3.15.2, macOS, 50 trials) — not a run of the staged kit.
   State it plainly, with the store identity check in the entrypoint, so the a9c65dc4 vs 6609dac
   distinction is no longer the record's responsibility to infer.
4. **The receipt shape:** the hashed receipt contains ONLY the deterministic rows; the scheduling
   counts (inside_attempts, blocked_inside, reads, writes) go in a separate, unhashed side file —
   reported, never compared. This is the fix for the structural receipt whose sha256 changes every
   run (verified: staged `0eb0ee5b…` vs repo copy with different counts).
5. **The kit's portability, disclosed:** the phase-1 kit's scripts hard-code `/root/workspace/...`
   paths and the `a9c65dc4` pin; `STRUCTURAL-LOCK-CHECK-20261127.py` is not executable (0644);
   the envelope receipt is byte-deterministic in this checkout with the same store+seed
   (`3ff6aee4…fba9`), but the "any contour" phrase is aspirational as staged. The follow-up
   states the requirement (checkout at the referenced commit/pin + the kit) and the exact
   one-command invocations (`sh RUN.sh`; `python3 STRUCTURAL-LOCK-CHECK-20261127.py`).
6. **The revision-5 envelope hashes:** `fbefb4ac…e16` and `08103259…` are cited but never
   published in the thread or the drop. Either publish the file that carries them, or retract the
   "committed before the first run" claim for the scale envelope.
7. **The two asserted probes are not staged:** the "six invoked, zero failed" read-invoked
   prototype and the remove-success echo (P1c) have no probe output in the staged kit (the kit
   contains `c4_doc_probe.py` — C4 doc semantics — not those probes). Publish the evidence or
   restate the claims as assertions.
8. **State the correction's exact scope** in one line: "This correction covers the earlier
   combined-store run (1,031 reads, 6,127 nulled, zero non-prefix). It does not retract the
   6609dac rows, which are yours; it does not re-assert the prediction as published, because it
   was not."
9. **Do not claim the full-envelope arm exists.** "When the full-envelope arm exists — 300-plus
   cycles, 4×–8× — it ships cold, one command" is forward-looking; the follow-up says when it
   will exist and what the recorded shape is (the 6609dac rows + the hashed-receipt protocol),
   not that it is ready.

---

## 4. Record facts relied on (each carry their basis)

- Prediction file: `PREDICTION-KVNLOO-6609DAC-ROWS.md` — 1,316 B, sha256
  `d2016cc0354cb9cf430c15f163e92c66911b8ec5b82192d087b3735e4e9f6209`; internal hash line
  `337e87d1e169b313b387fd6f6c6472a059b4098c474ad760993271549f39e0e7` (file + line).
- Committed hash in the reply: `337e87d1…e0e7` (reply matrix line 10; 05-VERIFICATION.md line 117).
- Kit arm: `PILOT-KIT-PHASE1/STRUCTURAL-LOCK-CHECK-20261127.py` lines 13–15 (KIT/REPO/PIN) — the
  copy there is byte-identical to the repo kit copy (`sha256` equal for STRUCTURAL-LOCK-CHECK,
  stall_probe, memory_tool_store, c4_doc_probe, RUN.sh, receipt.json); kit memory_tool_store.py
  sha256 `5d9e6632eb1f562a2d08bf5d4b87e9e78735066383b245ca2f4bf5bcb9de9b70`; script mode 0644.
- 6609dac artifact: `git ls-tree 6609dac tools/memory_tool_store.py` → blob `22c51a51…`;
  `git cat-file -p 6609dac:tools/memory_tool_store.py` → 48,459 B,
  sha256 `a43818a69ce7dad506f680e8701d7e4e665c73d853b0b4bd2776fa0747a1586a`.
- Kit wall: `git rev-parse a9c65dc43db9000e8b6e238b50916aa6fa32ff08` resolves; merge-base
  --is-ancestor returns 1 (a9c65dc4 is not an ancestor of 6609dac).
- Structural receipt: `PILOT-KIT-PHASE1/STRUCTURAL-LOCK-RECEIPT-20261127.json` natural_observation
  `inside_attempts 18516, blocked_inside 15534, success_inside 2982, reads 2155, writes 2177`;
  sha256 `0eb0ee5b6099e7bdcd8dfb849319ec867492387792598cbcb95e69ed94dfdc3c`.
- Envelope receipt: `PILOT-KIT-PHASE1/receipt.json` sha256 `3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9`
  (=UTF-8, matches the README reference).
- kvnloo's rows: comments 7211318206 and 7236460716 (both contain the 0/1028 / 0/6566 / 50/50 /
  refused/acquired table and the a43818a6…1586a file id).

*Deliverable produced from the record; no network, no posting, no code execution beyond git cat-file
and sha256sum. The follow-up comment itself is gated on the pair's word.*
