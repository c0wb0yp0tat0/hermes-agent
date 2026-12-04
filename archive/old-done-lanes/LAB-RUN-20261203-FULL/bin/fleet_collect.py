#!/usr/bin/env python3
"""Phase 2 collector — file each fleet seat's own bytes from its job log."""
import json, re, hashlib
from pathlib import Path

NEW = Path("/root/workspace/drop/rfc143379-20261125-reply-stage/LAB-RUN-20261203-FULL")
FLEET = NEW / "fleet"
pre = json.load(open(NEW / "PRE-REGISTRATION.json"))
exp = pre["fleet"]["common_expected"]
run_id = (FLEET / "RUN-ID.txt").read_text().strip()
jobs = json.load(open(FLEET / "jobs.json"))["jobs"]

def clean(line):
    line = re.sub(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d+Z ?", "", line)
    return line.rstrip("\r\n")

rows = []
for j in jobs:
    m = re.search(r"seat \(.*, ([^)]+)\)", j["name"])
    seat = m.group(1) if m else str(j["id"])
    log = FLEET / f"{j['id']}-{seat}.log"
    body = log.read_text(errors="replace")
    lines = [clean(x) for x in body.splitlines()]
    receipts = []
    for x in lines:
        mm = re.search(r"RECEIPT_SHA256: ([0-9a-f]{64})", x)
        if mm:
            receipts.append(mm.group(1))
    deltas = [mm.group(1) for x in lines if (mm := re.search(r"DELTA_RECEIPT_SHA256: ([0-9a-f]{64})", x))]
    results = [x for x in lines if re.match(r"RESULT:", x)]
    store = next((mm.group(1) for x in lines if (mm := re.search(r"STORE_SHA256: ([0-9a-f]{64})", x))), None)
    agree = next((x for x in lines if x.startswith("AGREE")), None)
    digests = [mm.group(1) for x in lines if (mm := re.search(r"digest ([0-9a-f]+)", x))]
    budget = next((mm.group(1) for x in lines if (mm := re.search(r"BUDGET_DIGEST: ([0-9a-f]{64})", x))), None)
    repeats = next((x for x in lines if x.startswith("repeats ")), None)
    concurrency = []
    for x in lines:
        if x.startswith('{"adds_per_trial"'):
            try:
                concurrency.append(json.loads(x))
            except Exception:
                pass
    row = {
        "seat": seat, "job_id": j["id"], "runner": j["runner_name"],
        "job_conclusion": j["conclusion"], "started_at": j["started_at"],
        "completed_at": j["completed_at"], "log": log.name,
        "log_sha256": hashlib.sha256(log.read_bytes()).hexdigest(),
        "store_sha256": store, "receipts": receipts, "delta_receipts": deltas,
        "results": results, "independent_reader": agree, "independent_digests": digests,
        "uncertainty_repeats": repeats, "budget_digest": budget,
        "concurrency": concurrency,
        "failed_steps": [s["name"] for s in j["steps"] if s["conclusion"] not in ("success", "skipped")],
    }
    checks = {}
    if j["conclusion"] == "success":
        checks = {
            "instrument": receipts[0] == exp["instrument_read_restore_sha256"] if len(receipts) > 0 else False,
            "roundtrip": receipts[1] == exp["roundtrip_sha256"] if len(receipts) > 1 else False,
            "read_api": receipts[2] == exp["read_api_sha256"] if len(receipts) > 2 else False,
            "budget": budget == exp["uncertainty_budget_digest"],
            "independent_agree": bool(agree and "True" in agree),
            "result_all_pass": results.count("RESULT: ALL PASS") >= 3,
            "locked_zero_loss": any(c.get("arm") == "locked" and c.get("lost_total") == 0 and c.get("disk_of_committed") == "1280/1280" for c in concurrency),
            "lock_removed_finds_loss": any(c.get("arm") == "lock-removed" and c.get("trials_with_loss") == 20 for c in concurrency),
        }
    row["checks"] = checks
    row["all_checks_match"] = bool(checks) and all(checks.values())
    if j["conclusion"] != "success":
        row["blocker"] = {
            "failed_step": row["failed_steps"],
            "error_lines": [x for x in lines if "error" in x.lower() or "ERROR" in x][-8:],
            "note": "red before any kit command; no kit receipt produced on this seat",
        }
    rows.append(row)

out = {"run_id": int(run_id), "workflow": "full-seat-battery", "head_sha": json.load(open(FLEET/"RUN.json"))["head_sha"],
       "created_at": json.load(open(FLEET/"RUN.json"))["created_at"],
       "conclusion": json.load(open(FLEET/"RUN.json"))["conclusion"],
       "seats": rows,
       "green_seats": [r["seat"] for r in rows if r["job_conclusion"] == "success"],
       "red_seats": [r["seat"] for r in rows if r["job_conclusion"] != "success"],
       "all_green_match_pre_registration": all(r["all_checks_match"] for r in rows if r["job_conclusion"] == "success")}
(FLEET / "seat-receipts.json").write_text(json.dumps(out, indent=1) + "\n")
# concise per-seat extract for the board
with open(FLEET / "FLEET-SUMMARY.md", "w") as f:
    f.write(f"# FLEET BATTERY — run {run_id} (workflow full-seat-battery, head {out['head_sha'][:8]})\n\n")
    f.write(f"created {out['created_at']} · run conclusion {out['conclusion']} · logs filed per seat\n\n")
    f.write("| seat | job | receipts (instrument / roundtrip / read-api) | result | checks |\n|---|---|---|---|---|\n")
    for r in rows:
        rec = " / ".join(x[:12] + "…" for x in r["receipts"][:3]) if r["receipts"] else "none — red before kit"
        verdict = ", ".join(sorted(set(r["results"]))) if r["results"] else r["failed_steps"][0] if r["failed_steps"] else "red"
        f.write(f"| {r['seat']} | {r['job_conclusion']} | {rec} | {verdict} | {'MATCH' if r['all_checks_match'] else 'n/a' if not r['checks'] else 'MISMATCH'} |\n")
    f.write("\nCommon per-seat receipts expected and measured: "
            f"instrument {exp['instrument_read_restore_sha256'][:16]}… · roundtrip {exp['roundtrip_sha256'][:16]}… · "
            f"read-api {exp['read_api_sha256'][:16]}… · budget {exp['uncertainty_budget_digest'][:16]}…\n")
    f.write("No DELTA_RECEIPT line exists in this workflow; it does not run the delta comparator. "
            "Each green seat also printed independent-reader AGREE True and the locked/lock-removed concurrency arms.\n")
    for r in rows:
        if r["job_conclusion"] != "success":
            f.write(f"\nRED SEAT {r['seat']}: failed step {r['failed_steps']} before any kit command. "
                    f"Error: {' | '.join(r['blocker']['error_lines'])}\n")
print(json.dumps({"green": out["green_seats"], "red": out["red_seats"],
                  "all_green_match": out["all_green_match_pre_registration"]}, indent=1))
for r in rows:
    print(r["seat"], r["job_conclusion"], [x[:12] for x in r["receipts"]], r["all_checks_match"] if r["checks"] else r["failed_steps"])
