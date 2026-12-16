"""Site survey — measure a repository with ARK's own instruments and bind the result.

Runs repo-forensics and compute-probe, registers both as artifacts, records one
claim per measurement, and exports the CEG and the decision ledger.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

_LOCAL = r"C:/Users/c0wb0y/hermes/elephant-audit/work/hunt2/venv/Scripts/academic-research-kernel.exe"
ARK = shutil.which("academic-research-kernel") or (_LOCAL if os.path.exists(_LOCAL) else "academic-research-kernel")


def cli(*args: str):
    p = subprocess.run([ARK, *args], capture_output=True, text=True)
    return p.returncode, ((p.stdout or "").strip() or (p.stderr or "").strip())


def ledger(db: str, *args: str):
    return cli("ledger", "--db", db, *args)


def main() -> int:
    repo = Path(sys.argv[1] if len(sys.argv) > 1 else "the-elephant").resolve()
    db = "site.db"
    here = Path.cwd()
    os.chdir(repo)
    try:
        rc_rf, rf_out = cli("repo-forensics", "--local-repo", str(repo))
    finally:
        os.chdir(here)
    if rc_rf != 0:
        print("repo-forensics failed:", rf_out[:400])
        return 1
    rf = json.loads(rf_out)
    Path("repo-forensics.json").write_text(json.dumps(rf, indent=2), encoding="utf-8")

    rc_cp, cp_out = cli("compute-probe", "--receipt", "--output", "compute-receipt.json")
    print("compute-probe rc", rc_cp)

    steps = {}
    steps["rf"] = ledger(db, "--action", "register-artifact", "--artifact-id", "A-RF",
                         "--artifact-kind", "data_snapshot", "--payload-file", "repo-forensics.json")
    steps["cp"] = ledger(db, "--action", "register-artifact", "--artifact-id", "A-CP",
                         "--artifact-kind", "compute_receipt", "--payload-file", "compute-receipt.json")

    core = rf.get("first_party_core") or {}
    tests = rf.get("unit_tests") or {}
    vend = rf.get("vendored_or_third_party") or {}
    s1 = (f"Repository composition ({repo.name}) measured by repo-forensics: "
          f"{rf.get('total_tracked_files')} tracked files, {rf.get('total_python_files')} python files, "
          f"{rf.get('estimated_total_python_lines')} estimated python lines; "
          f"first-party core {core.get('file_count')} files / {core.get('estimated_lines')} lines, "
          f"unit tests {tests.get('file_count')} files / {tests.get('estimated_lines')} lines, "
          f"vendored/third-party {vend.get('file_count')} files / {vend.get('estimated_lines')} lines.")
    steps["s1"] = ledger(db, "--action", "add-claim", "--claim-id", "S1",
                         "--claim-type", "empirical_finding", "--text", s1,
                         "--artifact-id", "A-RF", "--locator", "repo-forensics.json")

    cp_file = Path("compute-receipt.json")
    cp = json.loads(cp_file.read_text(encoding="utf-8")) if cp_file.exists() else {}
    hw = cp.get("hardware") or {}
    s2 = (f"Compute environment for this measurement: {hw.get('os')} {hw.get('architecture')}, "
          f"{hw.get('os_visible_cpus')} CPUs, python {(cp.get('environment') or {}).get('python')}, "
          f"receipt protocol {cp.get('protocol')}.")
    steps["s2"] = ledger(db, "--action", "add-claim", "--claim-id", "S2",
                         "--claim-type", "empirical_finding", "--text", s2,
                         "--artifact-id", "A-CP", "--locator", "compute-receipt.json")

    steps["ceg"] = ledger(db, "--action", "export-ceg", "--output", "ceg.json")
    steps["dec"] = ledger(db, "--action", "export-decisions", "--output", "decisions.json")

    ceg = json.loads(Path("ceg.json").read_text(encoding="utf-8")) if Path("ceg.json").exists() else {}
    out = dict(repo=str(repo), tracked=rf.get("total_tracked_files"),
               python_files=rf.get("total_python_files"),
               core_lines=core.get("estimated_lines"),
               test_lines=tests.get("estimated_lines"),
               vendored_lines=vend.get("estimated_lines"),
               graph_digest=ceg.get("graph_digest"), claims=len(ceg.get("claims") or []),
               receipt=cp.get("protocol"),
               failures={k: v[0] for k, v in steps.items() if v[0] != 0})
    Path("site-survey.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(json.dumps(out, indent=2))
    return 0 if not out["failures"] else 1


if __name__ == "__main__":
    sys.exit(main())
