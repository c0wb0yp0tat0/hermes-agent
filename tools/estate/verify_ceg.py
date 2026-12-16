"""Verify a foreign CEG on this seat: import, validate, re-export, compare digest."""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ARK = shutil.which("academic-research-kernel") or "academic-research-kernel"
EXPECTED = os.environ.get("EXPECTED_DIGEST", "")


def cli(*args: str):
    p = subprocess.run([ARK, *args], capture_output=True, text=True)
    return p.returncode, ((p.stdout or "").strip() or (p.stderr or "").strip())


def main() -> int:
    src = Path(sys.argv[1] if len(sys.argv) > 1 else "fixtures/estate-ceg.json")
    db = Path("verify.db")
    out = Path("re-export.json")
    rc_i, msg_i = cli("ledger", "--db", str(db), "--action", "import-ceg", "--payload-file", str(src))
    rc_v, msg_v = cli("ledger", "--db", str(db), "--action", "validate-ceg")
    cli("ledger", "--db", str(db), "--action", "export-ceg", "--output", str(out))
    try:
        exported = json.loads(out.read_text(encoding="utf-8"))
    except Exception:
        exported = {}
    try:
        incoming = json.loads(src.read_text(encoding="utf-8"))
    except Exception:
        incoming = {}
    res = dict(
        source=str(src), import_rc=rc_i, import_message=msg_i[:160],
        validate_rc=rc_v, validate_ok=('"valid": true' in msg_v),
        incoming_digest=incoming.get("graph_digest"), exported_digest=exported.get("graph_digest"),
        digest_stable=(incoming.get("graph_digest") is not None
                       and incoming.get("graph_digest") == exported.get("graph_digest")),
        expected=EXPECTED, matches_expected=(EXPECTED == incoming.get("graph_digest")),
        claims=len(exported.get("claims") or []),
        bytes=len(src.read_bytes()),
        sha256=hashlib.sha256(src.read_bytes()).hexdigest(),
        platform=sys.platform,
    )
    Path("verify.json").write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps(res, indent=2))
    return 0 if (res["validate_ok"] and res["digest_stable"] and res["matches_expected"]) else 1


if __name__ == "__main__":
    sys.exit(main())
