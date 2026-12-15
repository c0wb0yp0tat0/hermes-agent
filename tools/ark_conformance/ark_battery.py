"""ARK exploration battery — one harness, any version, comparative by construction.

Runs a fixed case list against a given academic-research-kernel binary and writes
one JSON matrix: {case, family, args, rc, expected, ok, out}. Two versions or two
architectures produce two matrices; the diff is the finding.

Usage: python ark_battery.py <ark-binary> <out.json> [label]
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

ARK = sys.argv[1]
OUT = Path(sys.argv[2])
LABEL = sys.argv[3] if len(sys.argv) > 3 else ARK

KINDS = ["data_snapshot", "source", "computed_evidence", "table_cell", "statistic_artifact",
         "research_object", "research_documents", "lineage_receipt", "paper_extraction",
         "paper_comparison", "reproduction_receipt", "literature_delta", "retraction_delta",
         "systematic_review", "evidence_receipt", "compute_receipt", "computation_artifact"]
TYPES = ["benchmark_result", "empirical_finding", "generic_claim", "methodological_assertion", "theoretical_claim"]
RELS = ["depends_on", "refines", "contradicts", "corroborates", "cites"]


def run(args: list[str]) -> tuple[int, str]:
    p = subprocess.run([ARK, *args], capture_output=True, text=True)
    return p.returncode, ((p.stdout or "").strip() or (p.stderr or "").strip())


def main() -> int:
    work = Path(tempfile.mkdtemp(prefix="arkbat_"))
    db = work / "a.db"
    rows = []

    def case(name: str, family: str, args: list[str], expect_ok: bool) -> tuple[int, str]:
        rc, out = run(args)
        rows.append(dict(case=name, family=family, rc=rc, expect_ok=expect_ok,
                         ok=(rc == 0) == expect_ok, out=out[:400]))
        return rc, out

    case("version", "surface", ["--version"], True)
    case("ledger_help", "surface", ["ledger", "--help"], True)

    for k in KINDS:
        case(f"artifact:{k}", "artifacts",
             ["ledger", "--db", str(db), "--action", "register-artifact", "--artifact-id", f"A-{k}",
              "--artifact-kind", k, "--payload-json", json.dumps({"path": "p", "sha256": "0" * 64, "note": "n"})],
             True)

    for t in TYPES:
        case(f"claim:{t}", "claims",
             ["ledger", "--db", str(db), "--action", "add-claim", "--claim-id", f"c-{t}",
              "--claim-type", t, "--text", "x", "--artifact-id", "A-data_snapshot", "--locator", "x:1"], True)
    case("claim:invalid_type", "claims",
         ["ledger", "--db", str(db), "--action", "add-claim", "--claim-id", "c-bad", "--claim-type", "empirical",
          "--text", "x", "--artifact-id", "A-data_snapshot", "--locator", "x:1"], False)
    case("claim:with_status_flag", "claims",
         ["ledger", "--db", str(db), "--action", "add-claim", "--claim-id", "c-st", "--claim-type", "generic_claim",
          "--text", "x", "--artifact-id", "A-data_snapshot", "--locator", "x:1", "--status", "supported"], False)
    case("claim:missing_locator", "claims",
         ["ledger", "--db", str(db), "--action", "add-claim", "--claim-id", "c-nl", "--claim-type", "generic_claim",
          "--text", "x", "--artifact-id", "A-data_snapshot"], False)
    case("claim:duplicate", "claims",
         ["ledger", "--db", str(db), "--action", "add-claim", "--claim-id", "c-generic_claim",
          "--claim-type", "generic_claim", "--text", "x", "--artifact-id", "A-data_snapshot", "--locator", "x:1"], False)

    for r in RELS:
        case(f"link:{r}", "links",
             ["ledger", "--db", str(db), "--action", "link-claims", "--claim-id", "c-empirical_finding",
              "--target-claim-id", "c-benchmark_result", "--relation", r], True)
    case("link:invalid", "links",
         ["ledger", "--db", str(db), "--action", "link-claims", "--claim-id", "c-empirical_finding",
          "--target-claim-id", "c-benchmark_result", "--relation", "supersedes"], False)

    case("decision:record", "decisions",
         ["ledger", "--db", str(db), "--action", "record-decision", "--decision-id", "d1",
          "--title", "t", "--rationale", "r", "--status", "active"], True)
    case("decision:uppercase_id", "decisions",
         ["ledger", "--db", str(db), "--action", "record-decision", "--decision-id", "D2",
          "--title", "t", "--rationale", "r", "--status", "active"], False)
    case("decision:bad_status", "decisions",
         ["ledger", "--db", str(db), "--action", "record-decision", "--decision-id", "d3",
          "--title", "t", "--rationale", "r", "--status", "pending"], False)
    case("decision:transition_pruned", "decisions",
         ["ledger", "--db", str(db), "--action", "transition-decision", "--decision-id", "d1",
          "--status", "pruned", "--rationale", "test"], True)
    case("decision:transition_active", "decisions",
         ["ledger", "--db", str(db), "--action", "transition-decision", "--decision-id", "d1",
          "--status", "active", "--rationale", "test"], True)
    case("decision:correct_negative", "decisions",
         ["ledger", "--db", str(db), "--action", "correct-decision", "--decision-id", "d1",
          "--verdict", "negative", "--rationale", "test"], True)

    case("validate:ceg_populated", "validators", ["ledger", "--db", str(db), "--action", "validate-ceg"], True)
    case("validate:decisions_populated", "validators", ["ledger", "--db", str(db), "--action", "validate-decisions"], True)
    empty = work / "empty.db"
    case("validate:ceg_empty", "validators", ["ledger", "--db", str(empty), "--action", "validate-ceg"], True)

    e1 = work / "e1.json"
    e2 = work / "e2.json"
    db2 = work / "b.db"
    case("export:ceg", "exports", ["ledger", "--db", str(db), "--action", "export-ceg", "--output", str(e1)], True)
    case("import:ceg", "exports", ["ledger", "--db", str(db2), "--action", "import-ceg", "--payload-file", str(e1)], True)
    case("export:ceg_after_import", "exports", ["ledger", "--db", str(db2), "--action", "export-ceg", "--output", str(e2)], True)
    case("export:decisions", "exports", ["ledger", "--db", str(db), "--action", "export-decisions", "--output", str(work / "d1.json")], True)

    def dig(p: Path):
        try:
            return json.loads(p.read_text(encoding="utf-8")).get("graph_digest")
        except Exception:
            return None

    meta = dict(
        label=LABEL,
        digest_export=dig(e1),
        digest_roundtrip=dig(e2),
        roundtrip_stable=dig(e1) is not None and dig(e1) == dig(e2),
        export_bytes=e1.stat().st_size if e1.exists() else None,
        export_crlf=b"\r\n" in e1.read_bytes() if e1.exists() else None,
        export_lf_only=(b"\r\n" not in e1.read_bytes()) if e1.exists() else None,
    )
    OUT.write_text(json.dumps(dict(meta=meta, rows=rows), indent=2), encoding="utf-8")
    passed = sum(1 for r in rows if r["ok"])
    summary = {k: v for k, v in meta.items() if k != "label"}
    print(json.dumps(dict(label=LABEL, cases=len(rows), passed=passed,
                          failed=[r["case"] for r in rows if not r["ok"]], **summary), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
