#!/usr/bin/env python3
"""xngg kernel rows for the 2026-12-03 lab run.

identity (research-object-identity) -> lineage/evidence receipts -> CEG row ->
decision ledger. Deterministic given the run directory and --timestamp.
Offline: imports only the local academic-research-kernel clone.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

KROOT = Path("/root/workspace/repos/academic-research-kernel")
BASE = Path("/root/workspace/drop/rfc143379-20261125-reply-stage")
sys.path.insert(0, str(KROOT / "skills/research-object-identity/scripts"))
sys.path.insert(0, str(KROOT / "skills/claim-evidence-graph/scripts"))
sys.path.insert(0, str(KROOT / "skills/decision-ledger/scripts"))
sys.path.insert(0, str(KROOT / "scripts"))

from identity import resolve, consume_receipt  # noqa: E402
from provenance import LineageGraph, validate_lineage, trace_origin  # noqa: E402
from shared_contracts.evidence import LineageVerificationContext  # noqa: E402
from graph import ClaimEvidenceGraph, ReceiptRef  # noqa: E402
from ledger import DecisionLedger, ReceiptRef as LedgerReceiptRef  # noqa: E402

VERIFY_CTX = LineageVerificationContext(content_root=Path("/"))

EXPECTED = json.loads((BASE / "LAB-RUN-20261203-FULL/PRE-REGISTRATION.json").read_text())["expected"]
# The REV pre-registration names the same receipts with clearer keys. Map them to the
# row names this script has always used; the sealed expectations are not edited.
_E = EXPECTED
EXPECTED = {
    "gate": {"sha256": _E["gate"]["sweep_sha256"]},
    "pilot": {"sha256": _E["pilot"]["receipt_sha256"]},
    "readkit_plain": {"sha256": _E["readkit"]["receipt_sha256"]},
    "read_entrypoint": {"sha256": _E["entrypoint"]["receipt_sha256"]},
    "read_contour": {"instrument_receipt": _E["contour"]["instrument_sha256"],
                     "comparator_receipt": _E["contour"]["comparator_sha256"]},
    "portable_crosscheck": {"instrument_receipt": _E["portable_kit"]["instrument_sha256"],
                            "comparator_receipt": _E["portable_kit"]["comparator_sha256"]},
    "sealed_rerun": _E["sealed_rerun"],
    "falsifier": _E["falsifier"],
}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def find_hash(text):
    m = re.search(r"RECEIPT_SHA256:\s*([0-9a-f]{64})", text)
    if not m:
        raise SystemExit("no RECEIPT_SHA256 in console output")
    return m.group(1)


LEGS = {
    "gate": {
        "source": BASE / "GATE-KIT-20261130/probes/probe.py",
        "cold": "work/gate/probes/probe.py",
        "artifact": "work/gate/results/sweep.csv",
        "console": "work/gate-console.txt",
        "expected": EXPECTED["gate"]["sha256"],
        "command": "sh RUN.sh (gate kit, cold copy)",
        "claim": "On the fixed aged-literal synthetic grid, K=10 fails the 300+ cycle 4x-8x worst-case floor on pve1; this is a property of the probe schedule, not a field measurement of K-recency.",
    },
    "pilot": {
        "source": BASE / "PILOT-KIT-PHASE1/stall_probe.py",
        "cold": "work/pilot/stall_probe.py",
        "artifact": "work/pilot/receipt.json",
        "console": "work/pilot-console.txt",
        "expected": EXPECTED["pilot"]["sha256"],
        "command": "sh RUN.sh (PILOT-KIT-PHASE1, cold copy)",
        "claim": "The phase-1 pilot kit reproduces GREEN-GREEN-GREEN-RED on pve1; both-removed RED is the expected falsifier arm.",
    },
    "readkit_plain": {
        "source": BASE / "two-repos-20261130/read-restore-two-way-door/plain/kit/stall_probe.py",
        "cold": "work/readkit/stall_probe.py",
        "artifact": "work/readkit/receipt.json",
        "console": "work/readkit-console.txt",
        "expected": EXPECTED["readkit_plain"]["sha256"],
        "command": "sh RUN.sh (two-repos plain kit, cold copy)",
        "claim": "The separately filed plain read-restore kit reproduces the same pilot envelope bytes 3ff6aee4 on pve1.",
    },
    "read_entrypoint": {
        "source": BASE / "corrected-6609dac-entrypoint-linux.py",
        "cold": "work/entrypoint.py",
        "artifact": "work/entrypoint-receipt.json",
        "console": "work/entrypoint-console.txt",
        "expected": EXPECTED["read_entrypoint"]["sha256"],
        "command": "python3 entrypoint.py (corrected 6609dac read entrypoint, cold copy)",
        "claim": "The corrected 6609dac read entrypoint reproduces ALL PASS with receipt 51b4a711 on pve1.",
    },
    "read_contour": {
        "source": BASE / "READ-RESTORE-CONTOUR-20261130/probes/read-restore-cycle-probe-contour.py",
        "cold": "work/contour/probes/read-restore-cycle-probe-contour.py",
        "artifact": "work/contour-console.txt",
        "console": "work/contour-console.txt",
        "expected": EXPECTED["read_contour"]["instrument_receipt"],
        "command": "HERMES_REPO=/root/workspace/repos/hermes-agent sh RUN.sh (contour kit, cold copy)",
        "claim": "The contour read instrument at pinned 6609dac reproduces ALL PASS on pve1: zero misses, cold-detail resolution 1.0, comparator UNCHANGED.",
    },
    "portable_crosscheck": {
        "source": Path("/root/workspace/repos/portable-instrument-kit/probes/read-restore-cycle-probe.py"),
        "cold": "work/pik/probes/read-restore-cycle-probe.py",
        "artifact": "work/pik-console.txt",
        "console": "work/pik-console.txt",
        "expected": EXPECTED["portable_crosscheck"]["instrument_receipt"],
        "command": "sh kit/run-read-restore.sh (portable-instrument-kit, cold copy)",
        "claim": "The portable-instrument-kit copy of the read instrument returns the same receipts 9e45b168/4fa0d60a on pve1.",
    },
    "sealed_rerun": {
        "source": BASE / "SEALED-RERUN-20261203/mine.py",
        "cold": "work/sealed/mine.py",
        "artifact": "sealed/mining-report.json",
        "console": "work/sealed/mine-console.txt",
        "expected": EXPECTED["sealed_rerun"]["mining-report.json"],
        "command": "python3 mine.py && python3 band.py && python3 refine.py (sealed scripts, cold copy)",
        "claim": "The sealed real-trace re-run reproduces byte-identical on pve1: one trace, 56 real ages, smallest certifiable K=57, K=60 clears the letter on that trace only.",
    },
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-dir", required=True)
    ap.add_argument("--timestamp", required=True, help="UTC RFC3339 run timestamp, recorded in event receipts")
    args = ap.parse_args()
    run = Path(args.run_dir).resolve()
    outdir = run / "framework"
    outdir.mkdir(parents=True, exist_ok=True)
    ts = args.timestamp

    actual = {}
    for leg, cfg in LEGS.items():
        artifact = run / cfg["artifact"]
        console = run / cfg["console"]
        if not artifact.exists() or not console.exists():
            raise SystemExit(f"MISSING {leg}: {artifact} / {console}")
        if leg in ("read_contour", "portable_crosscheck"):
            text = console.read_text(errors="replace")
            got = find_hash(text)
            delta = re.search(r"DELTA_RECEIPT_SHA256:\s*([0-9a-f]{64})", text)
            if not delta:
                raise SystemExit(f"MISSING comparator receipt in {console}")
            exp_delta = EXPECTED[leg]["comparator_receipt"]
            if delta.group(1) != exp_delta:
                raise SystemExit(f"DIVERGES {leg} comparator: {delta.group(1)} != {exp_delta}")
            if "RESULT: ALL PASS" not in text or "RESULT: UNCHANGED" not in text:
                raise SystemExit(f"DIVERGES {leg} verdict lines")
        else:
            got = sha(artifact)
        if got != cfg["expected"]:
            raise SystemExit(f"DIVERGES {leg}: {got} != {cfg['expected']}")
        for extra in ("band-report.json", "refine-report.json") if leg == "sealed_rerun" else ():
            p = run / "sealed" / extra
            if not p.exists() or sha(p) != EXPECTED["sealed_rerun"][extra]:
                raise SystemExit(f"DIVERGES sealed {extra}")
        actual[leg] = {"artifact_sha256": got, "artifact": str(artifact),
                       "console": str(console), "console_sha256": sha(console)}

    identity_rows = {}
    research_objects = []
    evidence_receipts = []
    lineage_rows = {}
    lineage_receipts = {}
    for leg, cfg in LEGS.items():
        source = Path(cfg["source"])
        cold = run / cfg["cold"]
        if not source.exists() or not cold.exists():
            raise SystemExit(f"MISSING identity input {leg}: {source} / {cold}")
        recs = []
        for label, path in (("durable source", source), ("cold copy", cold)):
            recs.append({
                "object_type": "Artifact",
                "identifiers": [{"type": "other", "value": "sha256:" + sha(path)}],
                "title": f"{leg} instrument bytes ({label})",
                "source": label,
                "queried_at": ts,
            })
        verdict = resolve(recs)
        identity_rows[leg] = verdict
        if verdict["verdict"] != "EXACT":
            raise SystemExit(f"IDENTITY {leg}: {verdict['verdict']} (expected EXACT)")

        receipt = {
            "schema_version": "1.0",
            "query": f"Does the {leg} cold run on pve1 reproduce the pre-registered receipt?",
            "identifiers": {"doi": None, "arxiv_id": None, "openalex_id": None, "pmid": None},
            "sources": [{"source": str(actual[leg]["console"]), "queried_at": ts, "status": "ok",
                         "coverage": "complete cold-run console plus output artifact",
                         "raw_identifier": "sha256:" + actual[leg]["artifact_sha256"]}],
            "claims": [{"claim": cfg["claim"], "evidence_type": "computed",
                        "source": str(actual[leg]["console"]),
                        "locator": str(actual[leg]["artifact"]) + "#sha256=" + actual[leg]["artifact_sha256"],
                        "support_status": "supported"}],
            "conflicts": [],
            "failures": [],
            "artifacts": [str(actual[leg]["artifact"]), str(actual[leg]["console"])],
            "generated_at": ts,
        }
        evidence_receipts.append(receipt)
        consumed = consume_receipt(receipt)
        research_objects.append({
            "object_id": f"artifact-{leg}-20261203",
            "object_type": "Artifact",
            "title": f"{leg} cold-run instrument and receipt (pve1, 2026-12-03)",
            "identifiers": verdict["merged_identifiers"],
            "manifestations": [],
            "relations": [],
            "lineage": [],
            "source_observations": consumed.get("source_observations", consumed.get("sources", [])),
            "uncertainty": consumed.get("uncertainty", verdict.get("uncertainty", [])),
        })

        graph = LineageGraph(root_dir="/")
        src_id, cold_id, rec_id, act_id = f"src-{leg}", f"cold-{leg}", f"receipt-{leg}", f"run-{leg}"
        graph.add_entity(src_id, "code_file", sha256=sha(source), locator=str(source).lstrip("/"))
        graph.add_entity(cold_id, "code_file", sha256=sha(cold), locator=str(cold).lstrip("/"))
        graph.add_entity(rec_id, "statistic_artifact", sha256=sha(actual[leg]["artifact"]),
                         locator=str(actual[leg]["artifact"]).lstrip("/"),
                         metadata={"receipt_sha256": actual[leg]["artifact_sha256"]})
        graph.add_activity(act_id, "computation_run", command=cfg["command"], script_id=cold_id,
                           parameters={"expected_receipt": cfg["expected"]},
                           environment={"seat": "pve1", "arch": "x86-64", "python": "3.13.5"},
                           timestamp=ts)
        graph.record_used(act_id, src_id)
        graph.record_used(act_id, cold_id)
        graph.record_generated(act_id, rec_id)
        graph.record_derivation(rec_id, src_id, activity_id=act_id)
        status = validate_lineage(graph, check_on_disk_hashes=True)
        if status[0] != "intact":
            raise SystemExit(f"LINEAGE {leg}: {status}")
        rec = trace_origin(graph, rec_id, check_on_disk_hashes=True, verification_context=VERIFY_CTX)
        lineage_receipts[leg] = rec.to_dict()
        lineage_rows[leg] = {"validation": status, "receipt_id": rec.receipt_id,
                             "receipt_digest": rec.receipt_digest}

    (outdir / "identity.json").write_text(json.dumps(identity_rows, indent=2, ensure_ascii=False))
    (outdir / "research-objects.json").write_text(json.dumps(research_objects, indent=2, ensure_ascii=False))
    (outdir / "evidence-receipts.json").write_text(json.dumps(evidence_receipts, indent=2, ensure_ascii=False))
    (outdir / "lineage-receipts.json").write_text(json.dumps(lineage_receipts, indent=2, ensure_ascii=False))

    ceg = ClaimEvidenceGraph(graph_id="lab-20261203", verification_context=VERIFY_CTX)
    for leg, rec in lineage_receipts.items():
        ceg.register_receipt(rec["receipt_id"], rec)
    claim_ids = {}
    for leg, cfg in LEGS.items():
        rec = lineage_receipts[leg]
        ref = ReceiptRef(kind="lineage", schema_version="lineage-receipt-1.0",
                         receipt_id=rec["receipt_id"], receipt_digest=rec["receipt_digest"])
        cid = f"claim-{leg}"
        claim_ids[leg] = cid
        ceg.add_claim(cid, cfg["claim"], target_work_id=f"artifact-{leg}-20261203",
                      locator=cfg["console"], claim_type="empirical_finding")
        ceg.add_evidence(f"ev-{leg}", "lineage_receipt", source_work_id=f"artifact-{leg}-20261203",
                         locator=cfg["artifact"], receipt_ref=ref,
                         content_sha256=sha(actual[leg]["artifact"]),
                         excerpt=f"receipt {actual[leg]['artifact_sha256']} (pre-registered match)")
        ceg.add_support_edge(f"ev-{leg}", cid, "supported", receipt_ref=ref)
    # The gate's live question is deliberately preserved as contradicted, not dropped.
    neg_text = "K=10 clears 3oltan's hard gate on the real trace."
    ceg.add_claim("claim-k10-clears-real-trace", neg_text,
                  target_work_id="artifact-sealed_rerun-20261203",
                  locator="sealed/mining-report.json#K10_corrected",
                  claim_type="empirical_finding")
    rec = lineage_receipts["sealed_rerun"]
    ref = ReceiptRef(kind="lineage", schema_version="lineage-receipt-1.0",
                     receipt_id=rec["receipt_id"], receipt_digest=rec["receipt_digest"])
    ceg.add_support_edge("ev-sealed_rerun", "claim-k10-clears-real-trace", "contradicted", receipt_ref=ref)
    ceg.add_claim_relation("claim-sealed_rerun", "claim-gate", "refines",
                           evidence_refs=["ev-sealed_rerun", "ev-gate"])
    ceg_ok, ceg_errors = ceg.validate_graph()
    if not ceg_ok:
        raise SystemExit(f"CEG invalid: {ceg_errors}")
    ceg_dict = ceg.to_dict()
    (outdir / "ceg.json").write_text(json.dumps(ceg_dict, indent=2, ensure_ascii=False))

    ledger = DecisionLedger(ledger_id="lab-20261203", verification_context=VERIFY_CTX)
    for leg, rec in lineage_receipts.items():
        ledger.register_receipt(rec["receipt_id"], rec)
    ledger.add_decision("d-lab-run",
                        "Run the pre-registered cold lab plan on pve1, offline, fresh copies only",
                        decision_type="explore")
    ledger.add_negative_result(
        "d-gate-fail",
        "Fixed synthetic gate remains FAIL at K=10 on pve1 (f4b47c10); no gate clearance claimed",
        locator="work/gate-console.txt")
    ledger.add_basis("d-gate-fail", "decision", "d-lab-run", receipt_ref=LedgerReceiptRef(
        kind="lineage", schema_version="lineage-receipt-1.0",
        receipt_id=lineage_receipts["gate"]["receipt_id"],
        receipt_digest=lineage_receipts["gate"]["receipt_digest"]))
    ledger.add_decision("d-read-adopt",
                        "Adopt today's cold-run receipts as the current pve1 instrument baseline",
                        decision_type="commit", locator="work/contour-console.txt")
    ledger.add_basis("d-read-adopt", "decision", "d-lab-run", receipt_ref=LedgerReceiptRef(
        kind="lineage", schema_version="lineage-receipt-1.0",
        receipt_id=lineage_receipts["read_contour"]["receipt_id"],
        receipt_digest=lineage_receipts["read_contour"]["receipt_digest"]))
    ledger.add_decision("d-sealed-scope",
                        "Cite the K=60 letter pass as one real trace only; the protocol bar stays unmet",
                        decision_type="commit", locator="sealed/mining-report.json")
    ledger.add_basis("d-sealed-scope", "decision", "d-lab-run", receipt_ref=LedgerReceiptRef(
        kind="lineage", schema_version="lineage-receipt-1.0",
        receipt_id=lineage_receipts["sealed_rerun"]["receipt_id"],
        receipt_digest=lineage_receipts["sealed_rerun"]["receipt_digest"]))
    ledger.add_decision("d-chip-pending",
                        "N1/N3/N4 on PocketCHIP at .203 remain pending; no current-seat ladder advance",
                        decision_type="explore")
    ledger.add_basis("d-chip-pending", "decision", "d-lab-run")
    ledger.add_decision("d-f2-scope",
                        "F2 synthetic-grid versus real-trace scoping remains open; the sealed one-trace pass is not a field claim",
                        decision_type="explore")
    ledger.add_basis("d-f2-scope", "decision", "d-sealed-scope")
    ledger.add_decision("d-room-turn",
                        "Feed the next room turn with these receipts; no public post without the pair's word",
                        decision_type="commit")
    ledger.add_basis("d-room-turn", "decision", "d-read-adopt")
    ledger_ok, ledger_errors = ledger.validate_ledger()
    if not ledger_ok:
        raise SystemExit(f"LEDGER invalid: {ledger_errors}")
    ledger_dict = ledger.to_dict()
    (outdir / "decision-ledger.json").write_text(json.dumps(ledger_dict, indent=2, ensure_ascii=False))

    # JSON-Schema validation of the two row families that have schemas.
    import jsonschema
    schema_dir = KROOT / "schemas"
    for name, rows in (("research-object", research_objects), ("evidence-receipt", evidence_receipts)):
        schema = json.loads((schema_dir / f"{name}.schema.json").read_text())
        for row in rows:
            jsonschema.validate(row, schema)
    jsonschema.validate(ceg_dict, json.loads((schema_dir / "claim-evidence-graph.schema.json").read_text()))
    jsonschema.validate(ledger_dict, json.loads((schema_dir / "decision-ledger-receipt.schema.json").read_text()))

    summary = {
        "identity": {k: v["verdict"] for k, v in identity_rows.items()},
        "lineage": lineage_rows,
        "ceg": {"valid": ceg_ok, "graph_id": ceg_dict["graph_id"],
                "graph_digest": ceg_dict["graph_digest"],
                "claims": len(ceg_dict["claims"]),
                "uncertainties": ceg_dict.get("uncertainties", [])},
        "ledger": {"valid": ledger_ok, "ledger_id": ledger_dict["ledger_id"],
                   "ledger_digest": ledger_dict["ledger_digest"],
                   "decisions": len(ledger_dict["decisions"]),
                   "uncertainties": ledger_dict.get("uncertainties", [])},
        "schemas": "research-object, evidence-receipt, claim-evidence-graph, decision-ledger-receipt: VALID",
        "artifact_receipts": {k: v["artifact_sha256"] for k, v in actual.items()},
    }
    (outdir / "VALIDATION.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()