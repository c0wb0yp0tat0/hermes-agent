#!/usr/bin/env python3
"""WASI transport legs — the verification path xngg named (issuecomment-7381137630).

The zero-runtime-import core is why this is possible: DP1-DP3 are pure stdlib and
pass plain dicts/strings across the line, so the same production bytes are exercised
standalone cold and under a WASI transport where a module ships. This script runs only
what exists: a module that is present, on a runtime that executes on this seat.

Per runtime it produces: the module sha + runtime sha/version + positive control +
7-case scorer table + 126-row transcript cross-checks, with UTC. Nothing is labelled
WASI that did not execute in a WASI runtime.
"""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys


def utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def run(cmd, *, env=None, stdin=None, timeout=300):
    p = subprocess.run(cmd, input=stdin, capture_output=True, text=True,
                       env=env or os.environ.copy(), timeout=timeout)
    return p.returncode, p.stdout, p.stderr


def runtime_version(runtime):
    rc, out, err = run([runtime, "--version"])
    txt = (out + err).strip().splitlines()
    return txt[0][:200] if txt else "version string not printed"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-dir", required=True)
    ap.add_argument("--seat", required=True)
    ap.add_argument("--module-dir", required=True)
    ap.add_argument("--record-dir", required=True)
    ap.add_argument("--runtime", action="append", required=True,
                    help="name=path, repeatable; order = WasmEdge, Node, wasm3, source")
    args = ap.parse_args()

    run_dir = Path(args.run_dir).resolve()
    out_dir = run_dir / "wasi" / args.seat
    out_dir.mkdir(parents=True, exist_ok=True)
    mod_dir = Path(args.module_dir).resolve()
    record_dir = Path(args.record_dir).resolve()
    scorer = mod_dir / "scorer.wasm"
    hello = mod_dir / "hello.wasm"
    xcheck = mod_dir / "xcheck.py"
    for f in (scorer, hello, xcheck):
        if not f.exists():
            raise SystemExit(f"MISSING WASI ARTIFACT: {f}")
    module_sha = sha(scorer)
    hello_sha = sha(hello)

    transcripts = sorted(record_dir.glob("*.jsonl"))
    if not transcripts:
        raise SystemExit(f"NO TRANSCRIPTS in {record_dir}")

    receipts = []
    all_ok = True
    for spec in args.runtime:
        name, _, path = spec.partition("=")
        runtime = Path(path).expanduser()
        if not runtime.exists():
            receipts.append({"seat": args.seat, "runtime": name, "status": "UNAVAILABLE",
                             "reason": f"runtime path absent: {runtime}", "utc": utc()})
            all_ok = False
            continue
        rsha = sha(runtime)
        rver = runtime_version(str(runtime))
        base_env = os.environ.copy()
        base_env["WASMEDGE"] = str(runtime)
        base_env["SCORER_WASM"] = str(scorer)
        base_env["WASMEDGE_LIB"] = str(Path.home() / ".wasmedge" / "lib")

        # 1. positive control: the module runs and prints wasi-ok
        rc_h, out_h, err_h = run([str(runtime), str(hello)], env=base_env)
        hello_ok = rc_h == 0 and out_h.strip() == "wasi-ok"
        (out_dir / f"{name}-hello.txt").write_text(
            f"UTC {utc()}\ncmd: {runtime} {hello}\nrc={rc_h}\nstdout:\n{out_h}\nstderr:\n{err_h}")

        # 2. the 7-case decision table, through xcheck's own runner
        rc_c, out_c, err_c = run([sys.executable, str(xcheck), "--cases",
                                  "--runtime", str(runtime)], env=base_env)
        (out_dir / f"{name}-cases.txt").write_text(
            f"UTC {utc()}\ncmd: xcheck.py --cases --runtime {runtime}\nrc={rc_c}\n{out_c}\n{err_c}")
        cm = re.search(r'\{\s*"cases".*?\}', out_c, re.S)
        case_json = json.loads(cm.group(0)) if cm else {}
        case_result = "RESULT: CASE-TABLE-PASS" in out_c
        cases_ok = rc_c == 0 and case_result and case_json.get("failures") == 0

        # 3. the 126-row transcripts, CPython declared label vs the WASI module
        tx = []
        for f in transcripts:
            rc_x, out_x, err_x = run([sys.executable, str(xcheck), "--file", str(f)],
                                     env=base_env, timeout=600)
            (out_dir / f"{name}-{f.stem}.txt").write_text(
                f"UTC {utc()}\ncmd: xcheck.py --file {f}\nruntime: {runtime}\nrc={rc_x}\n{out_x}\n{err_x}")
            jm = re.search(r'\{\s*"items".*?\}', out_x, re.S)
            xj = json.loads(jm.group(0)) if jm else {}
            xresult = "RESULT: RUNTIME-INVARIANT" in out_x
            xok = (rc_x == 0 and xresult and xj.get("items") == 126
                   and xj.get("agree") == 126 and xj.get("disagree") == 0
                   and xj.get("unscored") == 0 and xj.get("agreement") == 1.0)
            tx.append({"file": f.name, "report": xj, "result": xresult, "ok": xok})

        ok = bool(hello_ok and cases_ok and all(t["ok"] for t in tx))
        all_ok = all_ok and ok
        receipts.append({
            "seat": args.seat,
            "module": "scorer.wasm",
            "module_sha256": module_sha,
            "positive_control": {"module": "hello.wasm", "module_sha256": hello_sha,
                                 "stdout": out_h.strip(), "ok": hello_ok},
            "runtime": name,
            "runtime_path": str(runtime),
            "runtime_sha256": rsha,
            "runtime_version": rver,
            "case_table": {"report": case_json, "result": case_result, "ok": cases_ok},
            "transcript_xchecks": tx,
            "result": "WASI-LEG-PASS" if ok else "WASI-LEG-DIVERGENCE",
            "utc": utc(),
        })
        print(f"{args.seat} {name}: hello={hello_ok} cases={cases_ok} "
              f"transcripts={sum(t['ok'] for t in tx)}/{len(tx)} -> "
              f"{'WASI-LEG-PASS' if ok else 'WASI-LEG-DIVERGENCE'}")

    out = {"seat": args.seat, "module_sha256": module_sha, "hello_sha256": hello_sha,
           "transport_order": "WasmEdge bundle -> Node built-in WASI -> static wasm3 -> source",
           "receipts": receipts, "all_ok": all_ok, "utc": utc()}
    (out_dir / "receipts.json").write_text(json.dumps(out, indent=2))
    print(f"WROTE {out_dir / 'receipts.json'} all_ok={all_ok}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())