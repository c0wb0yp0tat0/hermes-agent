"""Arm B on a seat: import atomicity under child kill (Linux repeat)."""
from __future__ import annotations

import json
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ARK = shutil.which("academic-research-kernel") or "academic-research-kernel"
OUT = Path("armB2.json")


def run(*args: str):
    p = subprocess.run([ARK, "ledger", *args], capture_output=True, text=True)
    return p.returncode, ((p.stdout or "").strip() or (p.stderr or "").strip())


def main() -> int:
    work = Path(tempfile.mkdtemp(prefix="armb2_"))
    src = work / "src.db"
    run("--db", str(src), "--action", "register-artifact", "--artifact-id", "A1",
        "--artifact-kind", "data_snapshot", "--payload-json", json.dumps({"path": "p", "sha256": "0" * 64}))
    for i in range(300):
        rc, out = run("--db", str(src), "--action", "add-claim", "--claim-id", f"c{i:04d}",
                      "--claim-type", "generic_claim", "--text", f"c {i}", "--artifact-id", "A1",
                      "--locator", f"p:{i}")
        if rc:
            print("seed failed", i, out[:200])
            return 1
    big = work / "big.json"
    run("--db", str(src), "--action", "export-ceg", "--output", str(big))

    results = []
    for delay in (0.10, 0.20, 0.30, 0.45, 0.60):
        tgt = work / f"t{delay}.db"
        proc = subprocess.Popen([ARK, "ledger", "--db", str(tgt), "--action", "import-ceg",
                                 "--payload-file", str(big)], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        time.sleep(delay)
        killed = proc.poll() is None
        if killed:
            proc.kill()
        proc.wait()
        integrity, n = "no-db", 0
        if tgt.exists():
            con = sqlite3.connect(str(tgt))
            integrity = con.execute("PRAGMA integrity_check").fetchone()[0]
            n = con.execute("select count(*) from claims").fetchone()[0]
            con.close()
        results.append(dict(delay=delay, killed_mid_run=killed, claims=n, integrity=integrity))
    ok = all(r["claims"] == 0 and r["integrity"] in ("ok", "no-db") for r in results if r["killed_mid_run"])
    res = dict(platform=sys.platform, results=results, all_atomic=ok)
    OUT.write_text(json.dumps(res, indent=2))
    print(json.dumps(res, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
