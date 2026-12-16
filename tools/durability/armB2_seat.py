"""Arm B on a seat: import atomicity under child kill, sized for a real window.

A 300-claim import finishes faster than any kill delay on Linux, so the earlier
run measured startup, not the transaction. This version seeds 2,000 claims so the
import window is wide enough to interrupt, and reports whether the interrupt was
genuinely mid-transaction.
"""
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
SEED = 2000
DELAYS = (0.2, 0.5, 1.0, 1.5, 2.0)


def run(*args: str):
    p = subprocess.run([ARK, "ledger", *args], capture_output=True, text=True)
    return p.returncode, ((p.stdout or "").strip() or (p.stderr or "").strip())


def main() -> int:
    work = Path(tempfile.mkdtemp(prefix="armb2_"))
    src = work / "src.db"
    run("--db", str(src), "--action", "register-artifact", "--artifact-id", "A1",
        "--artifact-kind", "data_snapshot", "--payload-json", json.dumps({"path": "p", "sha256": "0" * 64}))
    t0 = time.time()
    for i in range(SEED):
        rc, out = run("--db", str(src), "--action", "add-claim", "--claim-id", f"c{i:05d}",
                      "--claim-type", "generic_claim", "--text", f"c {i}", "--artifact-id", "A1",
                      "--locator", f"p:{i}")
        if rc:
            print("seed failed", i, out[:200])
            return 1
    seed_s = round(time.time() - t0, 1)
    big = work / "big.json"
    run("--db", str(src), "--action", "export-ceg", "--output", str(big))

    results = []
    for delay in DELAYS:
        tgt = work / f"t{delay}.db"
        t1 = time.time()
        proc = subprocess.Popen([ARK, "ledger", "--db", str(tgt), "--action", "import-ceg",
                                 "--payload-file", str(big)], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        time.sleep(delay)
        alive = proc.poll() is None
        if alive:
            proc.kill()
        proc.wait()
        elapsed = round(time.time() - t1, 2)
        integrity, n = "no-db", 0
        if tgt.exists():
            con = sqlite3.connect(str(tgt))
            integrity = con.execute("PRAGMA integrity_check").fetchone()[0]
            n = con.execute("select count(*) from claims").fetchone()[0]
            con.close()
        results.append(dict(delay=delay, alive_at_kill=alive, claims=n, integrity=integrity,
                            elapsed=elapsed,
                            atomic=(n == 0 or n == SEED)))
    discriminating = any(r["alive_at_kill"] for r in results)
    ok = discriminating and all(r["atomic"] and r["integrity"] in ("ok", "no-db")
                                for r in results if r["alive_at_kill"])
    res = dict(platform=sys.platform, seed=SEED, seed_seconds=seed_s, results=results,
               discriminating=discriminating, all_atomic=ok)
    Path("armB2.json").write_text(json.dumps(res, indent=2))
    print(json.dumps(res, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
