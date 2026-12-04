#!/usr/bin/env python3
"""Law-and-ethics seat checker for the 2026-12-03 lab run.

Scores the nine checker sections on the seat's own evidence rule:
  3 = documented AND followed AND evidenced
  2 = documented and followed, evidence incomplete
  1 = documented only
  0 = nothing
A section is capped when a named gap is outside this run's evidence (offline
scope, a moved seat, an open scoping leg). Caps are stated, never hidden.
"""
import argparse
import hashlib
import json
import re
from pathlib import Path

BASE = Path("/root/workspace/drop/rfc143379-20261125-reply-stage")
PRE = json.loads((BASE / "LAB-RUN-20261203-FULL/PRE-REGISTRATION.json").read_text())


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


SECTIONS = {
    "Context & scope": {
        "practice": "Lab scope is declared; seats are named only when measured.",
        "doc": [Path("/root/AGENTS.md"), BASE / "LAB-TEST-PLAN-20261203-REV.md"],
        "followed": [("RUN-LOG.md", r"pve1"), ("RUN-LOG.md", r"PENDING|pending")],
        "evidence": [("cold/SHA256SUMS", "f4b47c106a75d534ae0d8a4290e42474c4f620ae438dffaa82d4c56b6611c050"),
                     ("PRE-REGISTRATION.sha256", r"[0-9a-f]{64}")],
        "cap": 3,
    },
    "Leadership & AI policy": {
        "practice": "The word gate holds: the run writes no public surface.",
        "doc": [Path("/root/AGENTS.md"), BASE / "FINAL-DRAFT-INTEGRATED.md"],
        "followed": [("RUN-LOG.md", r"no public writes|NO PUBLIC WRITES|offline")],
        "evidence": [],
        "cap": 2,
        "cap_reason": "offline run: public-surface non-posting is not independently evidenced here",
    },
    "Risk & impact assessment": {
        "practice": "Falsifiers and the FAIL stay first-class; the instrument must be able to fail.",
        "doc": [BASE / "GATE-KIT-20261130/README.md", BASE / "LAB-TEST-PLAN-20261203-REV.md"],
        "followed": [("cold/gate-console.txt", r'"verdict": "FAIL"|RECEIPT MATCH: CONFIRMED'),
                     ("cold/falsifier-console.txt", r"RESULT: FINDING")],
        "evidence": [("cold/SHA256SUMS", "f4b47c106a75d534ae0d8a4290e42474c4f620ae438dffaa82d4c56b6611c050")],
        "cap": 3,
    },
    "Resources & competence": {
        "practice": "A tool-capable seat runs the kits from a hash-gated manifest.",
        "doc": [BASE / "LAB-TEST-PLAN-20261203-REV.md"],
        "followed": [("cold/MANIFEST-CHECK.txt", r"MANIFEST OK|all OK")],
        "evidence": [("cold/SHA256SUMS", "51b4a711cd7e30a35d8fe9024497b6029abd0f8ae2a6f7ae823c5fc0409c6c3c")],
        "cap": 2,
        "cap_reason": "PocketCHIP (.203) current-seat competence is not re-evidenced; the uConsole is re-evidenced in uconsole-20261203 of this FULL run (this cap names only the chip)",
    },
    "AI system life cycle": {
        "practice": "Pinned bytes, fresh-copy runs, store sha gate, comparator control, reproducibility check.",
        "doc": [BASE / "READ-RESTORE-CONTOUR-20261130/README.md", BASE / "SEALED-RERUN-20261203/SEALED-RERUN-RECEIPT.md"],
        "followed": [("cold/contour-console.txt", r"STORE_BINDING: pinned"),
                     ("cold/contour-console.txt", r"RESULT: UNCHANGED"),
                     ("sealed/SEALED-COMPARE.txt", r"BYTE-IDENTICAL")],
        "evidence": [("cold/SHA256SUMS", "9e45b168282a9b97ccb5797373bff97230200348ebbce0321307c6f62735c462"),
                     ("sealed/SHA256SUMS", "233b453e33aea5ed354f1999cf71409a4de2c572b26d9012f3b265d4cae65392")],
        "cap": 3,
    },
    "Data for AI systems": {
        "practice": "The real trace is read read-only and its scope is declared.",
        "doc": [BASE / "SEALED-RERUN-20261203/SEALED-RERUN-RECEIPT.md"],
        "followed": [("sealed/SHA256SUMS", "2e243de42d1b7ab8057f77c00cd432f1d270ce6e900ce98f674ba45353c5ea41")],
        "evidence": [("sealed/SHA256SUMS", "7bbf9eae2029767e2411cc215500be8b9e0a3b576311d631b65ebf17ce70fdb7")],
        "cap": 2,
        "cap_reason": "one real trace only; F2 synthetic-grid versus real-trace scoping remains open",
    },
    "Transparency & use": {
        "practice": "Hashed receipts, unhashed env/date side files, and explicit claim scope travel together.",
        "doc": [BASE / "READ-RESTORE-CONTOUR-20261130/README.md", BASE / "two-repos-20261130/read-restore-two-way-door/plain/kit/READ-RESTORE.md"],
        "followed": [("cold/contour-console.txt", r"SIDE-ENV-DATE"),
                     ("cold/contour-console.txt", r"RECEIPT_SHA256: 9e45b168")],
        "evidence": [("cold/SHA256SUMS", "4fa0d60ad81ef84e46cde5e121437f2ddfe0339c42a3df9ef884d82490057131")],
        "cap": 3,
    },
    "Third parties & customers": {
        "practice": "Helpers and independent runners keep credit; nothing of the law seat goes public.",
        "doc": [BASE / "REPLY-DRAFT-20261202.md", BASE / "LAB-TEST-PLAN-20261203-REV.md"],
        "followed": [("RUN-LOG.md", r"no public writes|NO PUBLIC WRITES|offline")],
        "evidence": [],
        "cap": 2,
        "cap_reason": "external runner/thread credit rows are not re-fetched or re-evidenced offline",
    },
    "Monitoring, audit & improvement": {
        "practice": "The board, the kernel rows, and the sealed reproducibility check keep the loop auditable.",
        "doc": [BASE / "FRAMEWORK-BOARD-20261203.md", Path("/root/workspace/drop/ASKS-LIST.md")],
        "followed": [("framework/VALIDATION.json", r'"valid": true'),
                     ("sealed/SEALED-COMPARE.txt", r"BYTE-IDENTICAL")],
        "evidence": [("framework/VALIDATION.json", r"graph_digest")],
        "cap": 2,
        "cap_reason": "kaizen loop is partial; PROBE-C pass 1 is not re-run or re-evidenced in this offline plan",
    },
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-dir", required=True)
    args = ap.parse_args()
    run = Path(args.run_dir).resolve()

    def present(rel):
        p = run / rel
        return p.exists()

    def contains(rel, pattern):
        p = run / rel
        return p.exists() and re.search(pattern, p.read_text(errors="replace")) is not None

    sections = {}
    for name, spec in SECTIONS.items():
        doc_ok = all(p.exists() for p in spec["doc"])
        followed_ok = all(contains(rel, pat) for rel, pat in spec["followed"])
        evidence_ok = bool(spec["evidence"]) and all(contains(rel, pat) for rel, pat in spec["evidence"])
        if doc_ok and followed_ok and evidence_ok:
            rung = 3
        elif doc_ok and followed_ok:
            rung = 2
        elif doc_ok:
            rung = 1
        else:
            rung = 0
        rung = min(rung, spec.get("cap", 3))
        sections[name] = {
            "practice": spec["practice"],
            "documented": doc_ok,
            "followed": followed_ok,
            "evidenced": evidence_ok,
            "rung": rung,
            "cap_reason": spec.get("cap_reason"),
        }

    sealed_ok = all((run / "sealed" / f).exists() for f in
                    ("mining-report.json", "band-report.json", "refine-report.json"))
    legs = {
        "E1 sealed I2b / F2 mechanics": 3 if sealed_ok and contains("sealed/SEALED-COMPARE.txt", "BYTE-IDENTICAL") else 2,
        "gate/pilot/read instruments on both measured seats": 3 if all([
            contains("cold/gate-console.txt", "RECEIPT MATCH: CONFIRMED"),
            contains("cold/pilot-console.txt", "3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9"),
            contains("cold/contour-console.txt", "9e45b168282a9b97ccb5797373bff97230200348ebbce0321307c6f62735c462"),
            contains("uconsole-20261203/cold/gate-console.txt", "RECEIPT MATCH: CONFIRMED"),
            contains("uconsole-20261203/cold/pilot-console.txt", "3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9"),
            contains("uconsole-20261203/cold/contour-console.txt", "9e45b168282a9b97ccb5797373bff97230200348ebbce0321307c6f62735c462"),
        ]) else 2,
        "WASI transport legs": 3 if contains("wasi/pve1/receipts.json", '"all_ok": true') and contains("wasi/uconsole/receipts.json", '"all_ok": true') else 2,
        "N1/N3/N4 current PocketCHIP seat": "UNASSESSED (prior 3 at .243 only)",
        "N5/N8 uConsole phase-1 + WASI": "3 today; battery prior 3 only, not re-run" if contains("uconsole-20261203/seat-receipt.json", "d20e648f72ab95fdb5e833357fd3820012de4a7755cbbc883c34e5bd1febdc00") and contains("wasi/uconsole/receipts.json", '"all_ok": true') else "UNASSESSED (no fresh seat receipt)",
        "N5/N8 uConsole battery": "prior 3 only; not re-run (1d3c0dbf)",
        "fleet": "assessed today from the dispatched run's own job logs; a red provisioning seat is not a kit measurement" if contains("fleet/seat-receipts.json", '"all_green_match_pre_registration": true') else "on its own record, not assessed today",
        "Reply batch": 2,
        "Child RFC": 1,
    }
    expected_sections = dict(zip(sections.keys(), PRE["law_rungs_expected"].values()))
    discrepancies = []
    for name, rung in expected_sections.items():
        got = sections[name]["rung"]
        if got != rung:
            discrepancies.append({"section": name, "expected": rung, "actual": got,
                                  "reason": sections[name]["cap_reason"] or "check failed"})
    out = {
        "scale": "0 nothing / 1 documented / 2 documented+followed / 3 documented+followed+EVIDENCED",
        "rule": "a practice is embedded only at rung 3; caps are named, not hidden",
        "sections": sections,
        "legs": legs,
        "discrepancies": discrepancies,
    }
    dest = run / "framework"
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "law-rungs.json").write_text(json.dumps(out, indent=2, ensure_ascii=False))

    lines = ["# Law-and-ethics checker — 9-section stack (0–3, evidence rule)", "",
             "| section | documented | followed | evidenced | rung | cap/reason |",
             "|---|---|---|---|---|---|"]
    for name, row in sections.items():
        lines.append(f"| {name} | {row['documented']} | {row['followed']} | {row['evidenced']} | {row['rung']} | {row['cap_reason'] or ''} |")
    lines += ["", "## Leg rungs", "", "| leg | rung |", "|---|---|"]
    for leg, rung in legs.items():
        lines.append(f"| {leg} | {rung} |")
    lines += ["", f"Discrepancies vs pre-registration: {len(discrepancies)}", ""]
    (dest / "law-rungs.md").write_text("\n".join(lines))
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()