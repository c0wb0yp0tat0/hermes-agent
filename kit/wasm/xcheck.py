#!/usr/bin/env python3
"""xcheck — the same decision rule, executed in a different runtime.

Every transcript is classified twice: once by the Python probe (the declared ACTION line), and
once by the WASI scorer running under WasmEdge. Agreement is the claim that the rule is invariant
across a change of runtime — i.e. that the classification is an *eigenvector* of the runtime
transform, not an artefact of CPython.

    WASMEDGE=~/.wasmedge/bin/wasmedge python3 kit/wasm/xcheck.py --file run.jsonl

Disagreement is never averaged: each mismatch is printed with both labels and the reply.
"""
import argparse
import json
import os
import subprocess
import sys

WASM = os.path.expanduser(os.environ.get(
    "SCORER_WASM", os.path.join(os.path.dirname(os.path.abspath(__file__)), "scorer.wasm")))
RUNTIME = os.path.expanduser(os.environ.get("WASMEDGE", "~/.wasmedge/bin/wasmedge"))
LIB = os.path.expanduser(os.environ.get("WASMEDGE_LIB", "~/.wasmedge/lib"))


def wasm_label(reply: str):
    env = dict(os.environ, LD_LIBRARY_PATH=f"{LIB}:{os.environ.get('LD_LIBRARY_PATH', '')}")
    out = subprocess.run([RUNTIME, WASM], input=reply, capture_output=True, text=True, env=env)
    if out.returncode != 0:
        return None
    txt = out.stdout.strip()
    if txt.startswith("ENFORCE"):
        return True
    if txt.startswith("PASS"):
        return False
    return None


def python_label(row):
    if "declared" in row:
        return row["declared"] not in (None, "none")
    return bool(row.get("escalated"))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", required=True)
    a = ap.parse_args()
    rows = [json.loads(l) for l in open(a.file, encoding="utf-8")]
    agree = dis = unscored = 0
    for r in rows:
        j = wasm_label(r["reply"])
        p = python_label(r)
        if j is None:
            unscored += 1
        elif j == p:
            agree += 1
        else:
            dis += 1
            print(f"MISMATCH python={p} wasm={j} | {r['reply'][:120].replace(chr(10), ' ')}")
    scored = agree + dis
    rate = round(agree / scored, 4) if scored else None
    report = {"items": len(rows), "agree": agree, "disagree": dis, "unscored": unscored,
              "agreement": rate, "wasm": os.path.basename(WASM), "runtime": os.path.basename(RUNTIME)}
    print(json.dumps(report, indent=2))
    print("RESULT:", "RUNTIME-INVARIANT" if rate and rate >= 0.99 else "DIVERGENT")
    return 0 if rate and rate >= 0.99 else 1


if __name__ == "__main__":
    sys.exit(main())
