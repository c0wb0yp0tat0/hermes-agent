"""Emit an earned claim from a runner result — measurement becomes record.

The probe writes result JSON; this script asks the kernel to execute a real computation over
it (academic_check_percentage), binds a quantitative_audit artifact to that execution with the
payload omitted — the kernel writes its own canonical payload and a binding hmac — then adds
a claim supported by that artifact and validates with strict provenance.

That means a runner run leaves a ledger entry nobody typed: fewer hops between measurement
and record, and the entry is earned rather than asserted.

KEY SCOPE: the default key below is a PUBLIC DEMO KEY (the byte 0xaa repeated). Strict
validation under it proves store-local integrity — the receipt is internally consistent and
was minted by a kernel holding that key — NOT authenticity: anyone with this repository can
mint the same class of receipt. For authenticity, set ARK_EXECUTION_KEY_HEX to a private
per-run 64-hex value before invoking this script, and keep it: the same key is required to
re-validate the persistent receipts later. claim.json records which regime was used.

If the result carries no numeric consistency check this script falls back to the earlier
data_snapshot claim (still scoped by claim id, so ledgers federate without artifact-id collisions).
"""
from __future__ import annotations

import hashlib
import json
import os
import queue
import shutil
import sqlite3
import subprocess
import sys
import threading
import time
from pathlib import Path

ARK = os.environ.get("ARK_BIN") or shutil.which("academic-research-kernel") or "academic-research-kernel"
# A file-backed ledger needs a key to mint persistent execution receipts
# (docs/CONSUMER-PROVENANCE.md). This default is the PUBLIC DEMO KEY: it makes the
# conformance path reproducible, but it is not an authenticity boundary.
DEMO_KEY_HEX = "a" * 64
USING_DEMO_KEY = "ARK_EXECUTION_KEY_HEX" not in os.environ
os.environ.setdefault("ARK_EXECUTION_KEY_HEX", DEMO_KEY_HEX)
KEY_SCOPE = "public-demo (store-local integrity only)" if USING_DEMO_KEY else "caller-supplied"
KEY_FINGERPRINT = hashlib.sha256(bytes.fromhex(os.environ["ARK_EXECUTION_KEY_HEX"])).hexdigest()[:16]


class Server:
    def __init__(self):
        self.p = subprocess.Popen([ARK, "mcp"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=subprocess.DEVNULL, text=True, bufsize=1)
        self.q: queue.Queue = queue.Queue()
        threading.Thread(target=self._read, daemon=True).start()
        self.n = 1

    def _read(self):
        for line in self.p.stdout:
            try:
                self.q.put(json.loads(line))
            except Exception:
                pass

    def call(self, method, params, timeout=120):
        rid = self.n
        self.n += 1
        self.p.stdin.write(json.dumps({"jsonrpc": "2.0", "id": rid, "method": method, "params": params}) + "\n")
        self.p.stdin.flush()
        end = time.time() + timeout
        while time.time() < end:
            try:
                msg = self.q.get(timeout=max(0.1, end - time.time()))
            except queue.Empty:
                break
            if msg.get("id") == rid:
                return msg
        raise TimeoutError(method)

    def stop(self):
        try:
            self.p.kill()
        except Exception:
            pass


def payload(msg):
    try:
        c = msg["result"]["content"]
        return json.loads(c[0]["text"]) if c and "text" in c[0] else c
    except Exception:
        return msg


def numeric_check(doc):
    """Return (count, reported_percent, denominator) when the result is a percentage check."""
    if doc.get("occurrences") and doc.get("reused_with_conflict") is not None and doc.get("rate_per_100") is not None:
        return int(doc["reused_with_conflict"]), float(doc["rate_per_100"]), int(doc["occurrences"])
    if doc.get("common") and doc.get("agree") is not None:
        return int(doc["agree"]), round(100.0 * int(doc["agree"]) / int(doc["common"]), 4), int(doc["common"])
    return None


def ark_cli(db, *args):
    return subprocess.run([ARK, "ledger", "--db", str(db), *args], capture_output=True, text=True)


def main() -> int:
    result = Path(sys.argv[1] if len(sys.argv) > 1 else "result.json")
    claim_id = sys.argv[2] if len(sys.argv) > 2 else "R1"
    db = Path(sys.argv[3] if len(sys.argv) > 3 else "ark-runner.db")
    doc = json.loads(result.read_text(encoding="utf-8"))
    dig = hashlib.sha256(result.read_bytes()).hexdigest()
    text = doc.get("summary") or ("Runner result: the two seat implementations agree on %d of %d statements in this run."
                                  % (sum(1 for r in doc.get("rows", []) if r.get("ref") == r.get("copycat")),
                                     len(doc.get("rows", []))))
    artifact_id = f"A-{claim_id}"
    check = numeric_check(doc)
    print("result sha256", dig[:16], "rows", len(doc.get("rows", [])), "check", check)
    print("key_scope", KEY_SCOPE, "key_fingerprint", KEY_FINGERPRINT)

    if check:
        count, pct, denom = check
        s = Server()
        steps = {}
        try:
            s.call("initialize", {"protocolVersion": "2024-11-05", "capabilities": {},
                                  "clientInfo": {"name": "emit-claim", "version": "1"}})
            s.p.stdin.write(json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized", "params": {}}) + "\n")
            s.p.stdin.flush()
            steps["check"] = payload(s.call("tools/call", {
                "name": "academic_check_percentage",
                "arguments": {"db_path": str(db), "count": count, "percent": pct, "sample_size": denom}}))
            con = sqlite3.connect(str(db))
            rows = con.execute("select execution_id from kernel_executions").fetchall()
            con.close()
            steps["kernel_executions"] = len(rows)
            if not rows:
                print("no kernel execution recorded")
                return 1
            eid = rows[-1][0]
            steps["execution_id"] = eid
            steps["ingest"] = payload(s.call("tools/call", {
                "name": "research_artifact_ingest",
                "arguments": {"db_path": str(db), "artifact_id": artifact_id, "kind": "quantitative_audit",
                              "execution_id": eid, "require_kernel_execution": True}}))
            steps["claim"] = payload(s.call("tools/call", {
                "name": "claim_evidence_add",
                "arguments": {"db_path": str(db), "claim_id": claim_id, "claim_text": text,
                              "evidence": [[artifact_id, "supports", str(result).replace("\\", "/")]]}}))
            steps["strict"] = payload(s.call("tools/call", {
                "name": "claim_evidence_validate",
                "arguments": {"db_path": str(db), "strict_provenance": True}}))
        finally:
            s.stop()
        summary = (steps.get("strict") or {}).get("provenance_summary") or {}
        print("claim:", (steps.get("claim") or {}).get("status"))
        print("key_scope", KEY_SCOPE, "key_fingerprint", KEY_FINGERPRINT)
        print("strict valid:", (steps.get("strict") or {}).get("valid"),
              "kernel_executed_edges:", summary.get("kernel_executed_support_edges", 0))
        ok = (steps.get("strict") or {}).get("valid") is True and summary.get("kernel_executed_support_edges", 0) >= 1
    else:
        r = ark_cli(db, "--action", "register-artifact", "--artifact-id", artifact_id,
                    "--artifact-kind", "data_snapshot",
                    "--payload-json", json.dumps({"sha256": dig, "path": str(result).replace("\\", "/"),
                                                  "rows": len(doc.get("rows", [])), "execution_id": None}))
        if r.returncode != 0:
            print("artifact refused:", (r.stderr or r.stdout)[-300:])
            return 1
        c = ark_cli(db, "--action", "add-claim", "--claim-id", claim_id, "--claim-type", "empirical_finding",
                    "--text", text, "--artifact-id", artifact_id, "--locator", str(result).replace("\\", "/"))
        if c.returncode != 0:
            print("claim refused:", (c.stderr or c.stdout)[-300:])
            return 1
        print("claim:", json.loads(c.stdout).get("status"))
        ok = True
        for action in ("validate-ceg", "validate-decisions"):
            v = ark_cli(db, "--action", action)
            good = '"valid": true' in (v.stdout or "")
            print(action, "valid" if good else "INVALID")
            ok = ok and good

    if not ok:
        return 1
    Path("claim.json").write_text(json.dumps(dict(claim_id=claim_id, artifact_id=artifact_id,
                                                  text=text, db=str(db), key_scope=KEY_SCOPE,
                                                  key_fingerprint=KEY_FINGERPRINT), indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
