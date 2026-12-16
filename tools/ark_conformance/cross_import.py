"""Cross-platform import: every seat's CEG export, imported on this seat.

D3 of the pre-registration: the graph digest after importing an export produced
on a different platform. Reads a directory of per-seat artifacts, each holding
out.json and ceg-export.json.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ARK = "academic-research-kernel"


def run(*args: str) -> tuple[int, str]:
    p = subprocess.run([ARK, "ledger", *args], capture_output=True, text=True)
    return p.returncode, ((p.stdout or "").strip() or (p.stderr or "").strip())


def digest(path: Path) -> str | None:
    try:
        return json.loads(path.read_text(encoding="utf-8")).get("graph_digest")
    except Exception:
        return None


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "exports")
    rows = []
    work = Path(tempfile.mkdtemp(prefix="ximport_"))
    for export in sorted(root.rglob("ceg-export.json")):
        seat = export.parent.name
        meta = {}
        out = export.parent / "out.json"
        if out.exists():
            try:
                meta = json.loads(out.read_text(encoding="utf-8"))["meta"]
            except Exception:
                meta = {}
        db = work / f"{seat}.db"
        rc, msg = run("--db", str(db), "--action", "import-ceg", "--payload-file", str(export))
        re_out = work / f"{seat}-re.json"
        run("--db", str(db), "--action", "export-ceg", "--output", str(re_out))
        rows.append(dict(
            seat=meta.get("label", seat),
            export_digest=digest(export),
            import_rc=rc,
            reexport_digest=digest(re_out),
            cross_stable=(digest(export) is not None and digest(export) == digest(re_out)),
            import_error=None if rc == 0 else msg[:160],
        ))
    result = dict(rows=rows, all_cross_stable=bool(rows) and all(r["cross_stable"] for r in rows))
    print(json.dumps(result, indent=2))
    Path("cross-import.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    return 0 if result["all_cross_stable"] else 1


if __name__ == "__main__":
    sys.exit(main())
