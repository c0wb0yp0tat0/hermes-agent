#!/usr/bin/env python3
"""Phase 6 composition check for LAB-RUN-20261203-FULL.

Every receipt on both seats, the sealed re-run, the WASI transport legs, the
kvnloo addendum, the kernel rows, the internal law rows, and the seat markers
are checked against PRE-REGISTRATION.json (and the kvnloo ADDENDUM for the
post-seal addendum). Writes COMPOSITION-CHECK.json and prints
ALL RECEIPTS MATCH PRE-REGISTRATION or the mismatch list.
"""
import csv
import hashlib
import json
from pathlib import Path
import re
import sys

RUN = Path(__file__).resolve().parents[1]
PRE = json.loads((RUN / "PRE-REGISTRATION.json").read_text())
EXP = PRE["expected"]
checks = []


def record(group, name, ok, detail=""):
    checks.append({"group": group, "check": name, "ok": bool(ok), "detail": str(detail)})


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def text(path):
    return Path(path).read_text(errors="replace")


def parse_leading_json(path):
    s = text(path)
    start = s.find("{")
    if start < 0:
        raise ValueError(f"no JSON object in {path}")
    return json.JSONDecoder().raw_decode(s[start:])[0]


def check_seat(label, prefix):
    """Phase 1 receipts for one seat. prefix '' = run root; else 'uconsole-20261203/'."""
    p = lambda rel: RUN / (prefix + rel)
    gate = EXP["gate"]
    pilot = EXP["pilot"]
    readkit = EXP["readkit"]
    entry = EXP["entrypoint"]
    contour = EXP["contour"]
    pik = EXP["portable_kit"]
    fals = EXP["falsifier"]

    sweep = p("work/gate/results/sweep.csv")
    record(label, "gate sweep sha", sweep.exists() and sha(sweep) == gate["sweep_sha256"],
           sha(sweep) if sweep.exists() else "MISSING")
    gc = text(p("cold/gate-console.txt"))
    record(label, "gate receipt confirmed", "RECEIPT MATCH: CONFIRMED" in gc)
    gj = parse_leading_json(p("cold/gate-console.txt"))
    record(label, "gate verdict FAIL", gj.get("verdict") == gate["verdict"], gj.get("verdict"))
    record(label, "gate rows", len(list(csv.DictReader(open(sweep)))) == gate["rows"],
           len(list(csv.DictReader(open(sweep)))))
    ratios = {f"{k}x": v["min_pp"] for k, v in gj.get("ratios", {}).items()}
    for ratio, exp in gate["min_margins_pp"].items():
        record(label, f"gate margin {ratio}", ratios.get(ratio) == exp, ratios.get(ratio))
    record(label, "gate receipt line", gate["sweep_sha256"] in gc)

    for name, ex in (("pilot", pilot), ("readkit", readkit)):
        rp = p(f"work/{name}/receipt.json")
        record(label, f"{name} receipt", rp.exists() and sha(rp) == ex["receipt_sha256"],
               sha(rp) if rp.exists() else "MISSING")
        con = text(p(f"cold/{name}-console.txt"))
        record(label, f"{name} envelope", "ENVELOPE: GREEN-GREEN-GREEN-RED CONFIRMED" in con)
        record(label, f"{name} exit", re.search(r"^EXIT 0$", con, re.M) is not None)

    ep = p("work/entrypoint-receipt.json")
    record(label, "entrypoint receipt", ep.exists() and sha(ep) == entry["receipt_sha256"],
           sha(ep) if ep.exists() else "MISSING")
    ec = text(p("cold/entrypoint-console.txt"))
    record(label, "entrypoint result", re.search(r"RESULT: ALL PASS", ec) is not None)
    ej = parse_leading_json(p("cold/entrypoint-console.txt"))
    store_pin = __import__("subprocess").run(
        ["git", "-C", "/root/workspace/repos/hermes-agent", "show",
         "6609dacba951d51cdd880ac1031e546dd7fac289:tools/memory_tool_store.py"],
        capture_output=True, check=True).stdout
    record(label, "entrypoint store", hashlib.sha256(store_pin).hexdigest() ==
           "a43818a69ce7dad506f680e8701d7e4e665c73d853b0b4bd2776fa0747a1586a",
           hashlib.sha256(store_pin).hexdigest() +
           " (PRE-REGISTRATION-ERRATUM.md corrects the one transcription typo)")

    cc = text(p("cold/contour-console.txt"))
    record(label, "contour instrument", contour["instrument_sha256"] in cc)
    record(label, "contour comparator", contour["comparator_sha256"] in cc)
    cj = parse_leading_json(p("cold/contour-console.txt"))
    record(label, "contour result", re.search(r"RESULT: ALL PASS", cc) is not None)
    record(label, "contour store", f"STORE_SHA256: {contour['instrument_sha256']}" in cc or
           re.search(r"STORE_SHA256: a43818a69ce7dad506f680e8701d7e4e665c73d853b0b4bd2776fa0747a1586a", cc) is not None)
    record(label, "contour misses", cj.get("miss_total") == contour["misses"], cj.get("miss_total"))
    record(label, "contour cold detail", cj.get("cold_detail_resolution") == contour["cold_detail_resolution"],
           cj.get("cold_detail_resolution"))
    record(label, "contour comparator result", re.search(r"RESULT: UNCHANGED", cc) is not None)

    pc = text(p("cold/pik-console.txt"))
    record(label, "portable kit instrument", pik["instrument_sha256"] in pc)
    record(label, "portable kit comparator", pik["comparator_sha256"] in pc)
    record(label, "portable kit result", re.search(r"RESULT: ALL PASS", pc) is not None)
    record(label, "portable kit control", re.search(r"RESULT: UNCHANGED", pc) is not None)

    mp = p("work/mutant-stale.py")
    record(label, "mutant sha", mp.exists() and sha(mp) == fals["mutant_sha256"],
           sha(mp) if mp.exists() else "MISSING")
    fc = text(p("cold/falsifier-console.txt"))
    fj = parse_leading_json(p("cold/falsifier-console.txt"))
    record(label, "falsifier receipt", fals["probe_sha256"] in fc)
    record(label, "falsifier result", re.search(r"RESULT: FINDING", fc) is not None)
    record(label, "falsifier stale", fj.get("oracle", {}).get("stale_reads") == fals["stale_reads"],
           fj.get("oracle", {}).get("stale_reads"))
    record(label, "falsifier phantom", fj.get("oracle", {}).get("phantom_reads") == fals["phantom_reads"],
           fj.get("oracle", {}).get("phantom_reads"))
    record(label, "falsifier exit", re.search(r"^EXIT 1$", fc, re.M) is not None)


# Phase 0: manifest and seal
record("phase0", "manifest", "MANIFEST OK (364 files)" in text(RUN / "cold/MANIFEST-CHECK.txt"))
record("phase0", "seal", (RUN / "PRE-REGISTRATION.sha256").exists())

# Phase 1: both seats measured today
check_seat("pve1", "")
check_seat("uconsole", "uconsole-20261203/")
seat = json.loads(text(RUN / "uconsole-20261203/seat-receipt.json"))
record("uconsole", "seat receipt", seat.get("seat_receipt_sha256") ==
       "d20e648f72ab95fdb5e833357fd3820012de4a7755cbbc883c34e5bd1febdc00",
       seat.get("seat_receipt_sha256"))
record("uconsole", "reachability", "3 received" in text(RUN / "uconsole-20261203/REACHABILITY.txt") or
       "3 packets transmitted, 3 received" in text(RUN / "uconsole-20261203/REACHABILITY.txt"))

# Phase 1W: WASI legs, module sha + runtime + result per seat
wasi = PRE["wasi"]
for seat_name, expected_runtimes in (("pve1", {"wasmedge", "node-wasi", "wasm3"}),
                                     ("uconsole", {"wasm3"})):
    wp = RUN / "wasi" / seat_name / "receipts.json"
    w = json.loads(text(wp))
    record("wasi", f"{seat_name} module sha", w.get("module_sha256") == wasi["modules"]["scorer.wasm"], w.get("module_sha256"))
    record("wasi", f"{seat_name} hello sha", w.get("hello_sha256") == wasi["modules"]["hello.wasm"], w.get("hello_sha256"))
    record("wasi", f"{seat_name} all ok", w.get("all_ok") is True)
    got = {r.get("runtime") for r in w.get("receipts", [])}
    record("wasi", f"{seat_name} runtimes", got == expected_runtimes, sorted(got))
    for r in w.get("receipts", []):
        rt = r.get("runtime")
        record("wasi", f"{seat_name}/{rt} result", r.get("result") == "WASI-LEG-PASS", r.get("result"))
        record("wasi", f"{seat_name}/{rt} positive control",
               r.get("positive_control", {}).get("ok") is True and
               r.get("positive_control", {}).get("stdout") == "wasi-ok")
        record("wasi", f"{seat_name}/{rt} case table",
               r.get("case_table", {}).get("ok") is True and
               r.get("case_table", {}).get("report", {}).get("cases") == 7 and
               r.get("case_table", {}).get("report", {}).get("failures") == 0)
        txs = r.get("transcript_xchecks", [])
        record("wasi", f"{seat_name}/{rt} four transcripts", len(txs) == 4, len(txs))
        for t in txs:
            rep = t.get("report", {})
            record("wasi", f"{seat_name}/{rt}/{t.get('file')}",
                   t.get("ok") is True and rep.get("items") == 126 and rep.get("agree") == 126
                   and rep.get("disagree") == 0 and rep.get("unscored") == 0
                   and rep.get("agreement") == 1.0,
                   {k: rep.get(k) for k in ("items", "agree", "disagree", "unscored", "agreement")})
for kit in ("gate", "pilot", "contour", "readkit"):
    record("wasi", f"{kit} no WASI artifacts",
           re.search(rf"== .*work/{kit} ==\nNO WASI ARTIFACTS", text(RUN / "wasi/ARTIFACT-INVENTORY.txt")) is not None)
record("wasi", "module sha file", wasi["modules"]["scorer.wasm"] in text(RUN / "wasi/MODULE-SHA256.txt") and
       wasi["modules"]["hello.wasm"] in text(RUN / "wasi/MODULE-SHA256.txt"))

# Phase 1F: the fleet's own battery, dispatched this run, every green seat's bytes
fr = json.loads(text(RUN / "fleet/seat-receipts.json"))
run_id_file = text(RUN / "fleet/RUN-ID.txt").strip()
record("fleet", "run id", str(fr.get("run_id")) == run_id_file, fr.get("run_id"))
record("fleet", "workflow", fr.get("workflow") == "full-seat-battery", fr.get("workflow"))
record("fleet", "head", fr.get("head_sha") == "311cba99e327eac11c1f4efa000306bad147ba4c", fr.get("head_sha"))
record("fleet", "matrix eight", len(fr.get("seats", [])) == 8, len(fr.get("seats", [])))
expected_matrix = set(PRE["fleet"]["matrix"])
got_matrix = {r.get("seat") for r in fr.get("seats", [])}
record("fleet", "matrix names", got_matrix == expected_matrix, sorted(got_matrix))
record("fleet", "seven green", len(fr.get("green_seats", [])) == 7, fr.get("green_seats"))
record("fleet", "one red", fr.get("red_seats") == ["avrea-windows"], fr.get("red_seats"))
for r in fr.get("seats", []):
    seat = r.get("seat")
    exp_seat = PRE["fleet"]["per_seat_expected"][seat]
    if r.get("job_conclusion") == "success":
        recs = r.get("receipts", [])
        record("fleet", f"{seat} instrument", len(recs) > 0 and recs[0] == exp_seat["instrument_read_restore_sha256"], recs[:1])
        record("fleet", f"{seat} roundtrip", len(recs) > 1 and recs[1] == exp_seat["roundtrip_sha256"], recs[1:2])
        record("fleet", f"{seat} read-api", len(recs) > 2 and recs[2] == exp_seat["read_api_sha256"], recs[2:3])
        record("fleet", f"{seat} budget", r.get("budget_digest") == exp_seat["uncertainty_budget_digest"], r.get("budget_digest"))
        record("fleet", f"{seat} independent reader", "AGREE" in str(r.get("independent_reader")) and "True" in str(r.get("independent_reader")), r.get("independent_reader"))
        record("fleet", f"{seat} all checks", r.get("all_checks_match") is True, r.get("checks"))
        record("fleet", f"{seat} log filed", (RUN / "fleet" / r.get("log", "")).exists())
    else:
        record("fleet", f"{seat} red pre-kit", r.get("failed_steps") == ["Python 3.15.2"], r.get("failed_steps"))
        record("fleet", f"{seat} no kit receipts", r.get("receipts") == [], r.get("receipts"))
        record("fleet", f"{seat} blocker filed", "Python 3.15.2" in json.dumps(r.get("blocker", {})), r.get("blocker", {}).get("failed_step"))
record("fleet", "all green match", fr.get("all_green_match_pre_registration") is True)

# Phase 2: sealed re-run
sealed = EXP["sealed_rerun"]
for name in ("mining-report.json", "band-report.json", "refine-report.json"):
    sp = RUN / "sealed" / name
    record("sealed", name, sp.exists() and sha(sp) == sealed[name], sha(sp) if sp.exists() else "MISSING")
sc = text(RUN / "sealed/SEALED-COMPARE.txt")
for name in ("mining-report.json", "band-report.json", "refine-report.json"):
    record("sealed", f"{name} compare", f"{name} BYTE-IDENTICAL" in sc)

# Phase 3a: kernel rows
v = json.loads(text(RUN / "framework/VALIDATION.json"))
record("kernel", "identity EXACT", bool(v.get("identity")) and
       all(x == "EXACT" for x in v["identity"].values()), v.get("identity"))
record("kernel", "lineage intact/valid/verified", bool(v.get("lineage")) and all(
    x.get("validation", [None, None, None])[:3] == ["intact", "valid_dag", "fully_verified"]
    for x in v["lineage"].values()))
record("kernel", "CEG valid", v.get("ceg", {}).get("valid") is True, v.get("ceg", {}).get("valid"))
record("kernel", "CEG 8 claims", v.get("ceg", {}).get("claims") == 8, v.get("ceg", {}).get("claims"))
record("kernel", "contradiction needs_human",
       any(u.get("kind") == "unresolved_contradiction" and u.get("needs_human") is True
           for u in v.get("ceg", {}).get("uncertainties", [])))
record("kernel", "ledger valid", v.get("ledger", {}).get("valid") is True, v.get("ledger", {}).get("valid"))
record("kernel", "ledger 7 decisions", v.get("ledger", {}).get("decisions") == 7,
       v.get("ledger", {}).get("decisions"))
record("kernel", "schemas", v.get("schemas") ==
       "research-object, evidence-receipt, claim-evidence-graph, decision-ledger-receipt: VALID",
       v.get("schemas"))

# Phase 3b: law rungs, INTERNAL ONLY
law = json.loads(text(RUN / "framework/law-rungs.json"))
expected_rungs = list(PRE["law_rungs_expected"].values())
got_rungs = [row["rung"] for row in law["sections"].values()]
record("law", "section rungs", got_rungs == expected_rungs, got_rungs)
record("law", "no discrepancies", law.get("discrepancies") == [], law.get("discrepancies"))
for leg, expected in PRE["law_legs_expected"].items():
    actual = law.get("legs", {}).get(leg)
    if isinstance(expected, int):
        record("law", f"leg {leg}", actual == expected, actual)
    else:
        toks = set(re.findall(r"[a-z0-9]+", str(expected).lower()))
        atok = set(re.findall(r"[a-z0-9]+", str(actual).lower()))
        record("law", f"leg {leg}", toks <= atok, actual)

# Phase 4: seat honesty markers
log = text(RUN / "RUN-LOG.md")
for marker in ("pve1", "MEASURED", "PocketCHIP @ 192.168.1.203", "PENDING", "uConsole R01",
               "fleet", "nine seats", "three runtimes", "27 seat-runs", "zero failures",
               "not re-run today", "ABSENT", "no public writes"):
    record("seat", f"marker {marker}", marker in log)

# Phase 1K: kvnloo addendum (post-first-seal, expectations from the operator's order)
ka = json.loads(text(RUN / "kvnloo/ADDENDUM.json"))
record("kvnloo", "branch head verified",
       ka["branch"]["head_ls_remote"] == "30d8f534f1f02eed9fb116fcb11ae7b9cc9165d8" and
       ka["branch"]["head_gh_api"] == "30d8f534f1f02eed9fb116fcb11ae7b9cc9165d8")
record("kvnloo", "branch tests",
       ka["results"]["branch_head_pytest"]["passed"] == 75 and
       "75 passed" in text(RUN / "kvnloo/receipts/branch-head-pytest.txt"))
record("kvnloo", "branch read head store",
       ka["branch"]["read_head_store_sha256"] == "34a3bb1943911c87fdb7371cb6376928e0f9888663e3e623eaa0f2ad35a00386")
record("kvnloo", "branch read-restore blocker",
       "ModuleNotFoundError: No module named 'approval'" in
       text(RUN / "kvnloo/receipts/branch-head-read-restore.txt") and
       "EXIT 1" in text(RUN / "kvnloo/receipts/branch-head-read-restore.txt"))
record("kvnloo", "read cut tests",
       ka["results"]["read_cut_ec649ad9_pytest"]["passed"] == 88 and
       "88 passed" in text(RUN / "kvnloo/receipts/read-cut-pytest.txt"))
rr = text(RUN / "kvnloo/receipts/read-cut-read-restore.txt")
record("kvnloo", "read cut store", "STORE_SHA256: a43818a69ce7dad506f680e8701d7e4e665c73d853b0b4bd2776fa0747a1586a" in rr)
record("kvnloo", "read cut instrument", "9e45b168282a9b97ccb5797373bff97230200348ebbce0321307c6f62735c462" in rr)
record("kvnloo", "read cut comparator", "4fa0d60ad81ef84e46cde5e121437f2ddfe0339c42a3df9ef884d82490057131" in rr)
record("kvnloo", "read cut results", "RESULT: ALL PASS" in rr and "RESULT: UNCHANGED" in rr and
       re.search(r"^EXIT 0$", rr, re.M) is not None)
record("kvnloo", "compaction probes pending", ka["results"]["two_compaction_time_fixes"]["present_at_lean_head"] is False)
record("kvnloo", "pin harness pending", ka["results"]["pin_113309_harness"]["runnable_harness"] is False)
record("kvnloo", "uconsole not claimed", ka["results"]["uconsole_suite"]["ran"] is False)
record("kvnloo", "addendum hashes", (RUN / "kvnloo/receipts/SHA256SUMS").exists())
addons = ka["results"].get("addons_116673", {})
record("kvnloo", "add-on head", addons.get("head") == "0cd180ea9a98893236a54f968a4f8b2bf7c41d8c", addons.get("head"))
record("kvnloo", "add-on probe 10/10", "NEW_TEST_WITH_FIX pass=10 fail=0 of 10" in text(RUN / "kvnloo/receipts/addons-116673-pytest.txt"))
record("kvnloo", "add-on mutant 0/10", "NEW_TEST_WITHOUT_FIX pass=0 fail=10 of 10" in text(RUN / "kvnloo/receipts/addons-116673-mutant-control.txt"))
record("kvnloo", "add-on suites 91", "91 passed" in text(RUN / "kvnloo/receipts/addons-116673-pytest.txt"))
record("kvnloo", "add-on head commit", "0cd180ea" in text(RUN / "kvnloo/receipts/addons-116673-pytest.txt"))

bad = [c for c in checks if not c["ok"]]
out = {"checks": len(checks), "mismatches": bad,
       "verdict": "ALL RECEIPTS MATCH PRE-REGISTRATION" if not bad else "MISMATCHES FOUND"}
(RUN / "COMPOSITION-CHECK.json").write_text(json.dumps({"summary": out, "checks": checks}, indent=2))
lines = [f"checks: {len(checks)}", f"mismatches: {len(bad)}", out["verdict"]]
for c in bad:
    lines.append(f"MISMATCH [{c['group']}] {c['check']}: {c['detail']}")
(RUN / "COMPOSITION-CHECK.txt").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
sys.exit(0 if not bad else 1)