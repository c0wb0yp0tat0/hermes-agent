#!/usr/bin/env python3
"""Build the uConsole seat receipt from the day's deterministic rows only.

The lab's v2 discipline: the hashed receipt carries deterministic rows; host, kernel
and UTC live in a separate unhashed side file. Same inputs -> same seat receipt.
"""
import hashlib
import json
import platform
import re
import sys
from pathlib import Path

RUN = Path(__file__).resolve().parent
COLD = RUN / "cold"
WORK = RUN / "work"

EXPECTED = {
    "gate": "f4b47c106a75d534ae0d8a4290e42474c4f620ae438dffaa82d4c56b6611c050",
    "pilot": "3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9",
    "readkit": "3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9",
    "entrypoint": "51b4a711cd7e30a35d8fe9024497b6029abd0f8ae2a6f7ae823c5fc0409c6c3c",
    "contour": "9e45b168282a9b97ccb5797373bff97230200348ebbce0321307c6f62735c462",
    "contour_delta": "4fa0d60ad81ef84e46cde5e121437f2ddfe0339c42a3df9ef884d82490057131",
    "pik": "9e45b168282a9b97ccb5797373bff97230200348ebbce0321307c6f62735c462",
    "pik_delta": "4fa0d60ad81ef84e46cde5e121437f2ddfe0339c42a3df9ef884d82490057131",
    "mutant": "f4ddc1b24111971f0693b6b2cc633baf36c4c5847f9c358bdb8435c8c2d5a66f",
    "falsifier": "954f07d3acc263e1ff3445714bb983bae828904d850fd2b83d1da8cb7a79fb04",
}


def text(name):
    return (COLD / name).read_text(errors="replace")


def last(pattern, body):
    hits = re.findall(pattern, body)
    if not hits:
        raise SystemExit(f"MISSING pattern {pattern!r}")
    return hits[-1]


def sha_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


gate_console = text("gate-console.txt")
pilot_console = text("pilot-console.txt")
readkit_console = text("readkit-console.txt")
entry_console = text("entrypoint-console.txt")
contour_console = text("contour-console.txt")
pik_console = text("pik-console.txt")
fals_console = text("falsifier-console.txt")

gate_rows = int(last(r"done (\d+)", gate_console))
gate_verdict = last(r'"verdict": "([A-Z]+)"', gate_console)
gate_receipt = sha_file(WORK / "gate/results/sweep.csv")
pilot_receipt = last(r"(?m)^RECEIPT_SHA256: ([0-9a-f]{64})$", pilot_console)
readkit_receipt = last(r"(?m)^RECEIPT_SHA256: ([0-9a-f]{64})$", readkit_console)
entry_receipt = last(r"(?m)^RECEIPT_SHA256: ([0-9a-f]{64})$", entry_console)
contour_receipt = last(r"(?m)^RECEIPT_SHA256: ([0-9a-f]{64})$", contour_console)
contour_delta = last(r"DELTA_RECEIPT_SHA256: ([0-9a-f]{64})", contour_console)
pik_receipt = last(r"(?m)^RECEIPT_SHA256: ([0-9a-f]{64})$", pik_console)
pik_delta = last(r"DELTA_RECEIPT_SHA256: ([0-9a-f]{64})", pik_console)
mutant_sha = sha_file(WORK / "mutant-stale.py")
fals_receipt = last(r"(?m)^RECEIPT_SHA256: ([0-9a-f]{64})$", fals_console)

actual = {
    "gate": gate_receipt, "pilot": pilot_receipt, "readkit": readkit_receipt,
    "entrypoint": entry_receipt, "contour": contour_receipt,
    "contour_delta": contour_delta, "pik": pik_receipt, "pik_delta": pik_delta,
    "mutant": mutant_sha, "falsifier": fals_receipt,
}
for key, want in EXPECTED.items():
    got = actual[key]
    if got != want:
        raise SystemExit(f"DIVERGES {key}: got {got}, expected {want}")

checks = {
    "gate_receipt_match": "RECEIPT MATCH: CONFIRMED" in gate_console,
    "pilot_envelope": "ENVELOPE: GREEN-GREEN-GREEN-RED CONFIRMED" in pilot_console,
    "readkit_envelope": "ENVELOPE: GREEN-GREEN-GREEN-RED CONFIRMED" in readkit_console,
    "entrypoint_pass": "RESULT: ALL PASS" in entry_console,
    "contour_pass": "RESULT: ALL PASS" in contour_console,
    "contour_unchanged": "RESULT: UNCHANGED" in contour_console,
    "pik_pass": "RESULT: ALL PASS" in pik_console,
    "pik_unchanged": "RESULT: UNCHANGED" in pik_console,
    "falsifier_caught": "RESULT: FINDING" in fals_console,
    "mutant_sha_check": "OK" in (WORK / "mutant-sha-check.txt").read_text(),
}
failed = [k for k, v in checks.items() if not v]
if failed:
    raise SystemExit("CHECK FAILED: " + ", ".join(failed))

os_pretty = "unknown"
for line in Path("/etc/os-release").read_text().splitlines():
    if line.startswith("PRETTY_NAME="):
        os_pretty = line.split("=", 1)[1].strip().strip('"')

rows = {
    "schema": "seat-deterministic-rows-1.0",
    "seat": "uConsole-R01",
    "arch": platform.machine(),
    "os": os_pretty,
    "python": ".".join(map(str, sys.version_info[:3])),
    "store_pin": "6609dacba951d51cdd880ac1031e546dd7fac289",
    "gate": {"sweep_sha256": gate_receipt, "verdict": gate_verdict, "rows": gate_rows},
    "pilot": {"receipt_sha256": pilot_receipt, "envelope": "GREEN-GREEN-GREEN-RED"},
    "readkit": {"receipt_sha256": readkit_receipt, "envelope": "GREEN-GREEN-GREEN-RED"},
    "entrypoint": {"receipt_sha256": entry_receipt, "result": "ALL PASS"},
    "contour": {"cycles": 320, "instrument_receipt_sha256": contour_receipt,
                "comparator_receipt_sha256": contour_delta,
                "result": "ALL PASS", "comparator": "UNCHANGED"},
    "portable": {"cycles": 320, "instrument_receipt_sha256": pik_receipt,
                 "comparator_receipt_sha256": pik_delta,
                 "result": "ALL PASS", "comparator": "UNCHANGED"},
    "falsifier": {"mutant_sha256": mutant_sha, "probe_receipt_sha256": fals_receipt,
                  "result": "FINDING", "stale_reads": 50, "phantom_reads": 0,
                  "exit": 1},
}
receipt = hashlib.sha256(json.dumps(rows, sort_keys=True).encode()).hexdigest()
out = {
    "rows": rows,
    "seat_receipt_sha256": receipt,
    "formula": "sha256(json.dumps(rows, sort_keys=True).encode()) — deterministic rows only; ts-free",
}
(RUN / "seat-receipt.json").write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
side = {
    "host": platform.node(),
    "kernel": platform.platform(),
    "utc": __import__("datetime").datetime.now(__import__("datetime").timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "note": "unhashed; host, kernel and UTC live here so the seat receipt carries only deterministic rows",
}
(RUN / "seat-side.json").write_text(json.dumps(side, indent=2) + "\n")
print("SEAT_RECEIPT", receipt)
print("CHECKS", json.dumps(checks, sort_keys=True))
print("WROTE", RUN / "seat-receipt.json")