"""checks.py - the ten contradiction flags as executable strata (CF-1..CF-10).

  python3 checks.py            # every check, one row each
  python3 checks.py CF-5 CF-3  # named rows only

Exit: 0 every applicable check PASS · 1 a check FAILED (the row names it)
      3 no FAIL, but at least one check is NOT-RUN (an incomplete stratum).

The rows (the human sentences) live in CONTRADICTIONS.md; this file is the check
column. Three states, and they are never folded together:

  PASS     the bytes decide it, and they agree with the row.
  FAIL     the bytes decide it, and they contradict the row.
  NOT-RUN  the bytes needed to decide it are not in this kit. A NOT-RUN is a
           declared stratum, not a green, and never enters a pass count.

PIK discipline this file follows (c0wb0yp0tat0/portable-instrument-kit @ master):
  EVIDENCE.md L76-85   report per stratum, never a single pooled pass rate;
                       one green on one stratum is not evidence.
  EVIDENCE.md L102-105 invariance is the test: a rule that changes with the
                       runtime was never the rule.
  LAB-SEATS.md L52     a queued job is `pending`, not `green` - so NOT-RUN here.
  README.md L43-45     a seat that cannot obtain a runtime records a gap and
                       still counts its other checks; a step that fails prints
                       its own output.
  COUNTERS.md L19-20   a gate a hardcoded echo can satisfy is not a gate; every
                       digest checked here is recomputed from measured rows.
"""
import ast
import csv
import hashlib
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CSV_REL = "results/sweep-distinct.csv"
# the store's byte pin: also asserted by arm.py's C4 before a single row is measured
STORE_PIN = "e48b8cf8a4f53b1afef891c9467775af1595f2dd6520a09ea05329fbaeffb67b"
# the published probe.py at b39d2046 is NOT shipped in this flat kit (see CF-7).
# Only the documented prefix is carried; the full digest is not claimed here.
PUBLISHED_PROBE_PREFIX = "b39d2046"
FORBIDDEN_DEFS = {"cycle", "token_stream", "Window", "compress_cut", "demand_age", "run_sweep"}
PASS, FAIL, NOTRUN = "PASS", "FAIL", "NOT-RUN"


class Ambiguous(Exception):
    """Two different files under one basename: the check fails by name, not by crash.
    Only this exception is caught by run(); any other error is a bug and must stay loud."""


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def find(name):
    """The kit resolves a shipped file by basename in two layouts, in this order:
    HERE/<name> (flat gist) then HERE/probes/<name> (tree). A file present in
    both must be byte-identical; two different bytes under one name is the
    ambiguity K3 removed, and it fails rather than falls back."""
    a = HERE / name
    b = HERE / "probes" / name
    if a.is_file() and b.is_file() and sha(a) != sha(b):
        raise Ambiguous("AMBIGUOUS: ./%s and ./probes/%s differ; the manifest keys are "
                        "basenames, so this kit does not say which copy is the artifact" % (name, name))
    if a.is_file():
        return a
    if b.is_file():
        return b
    return None


def rows():
    p = HERE / CSV_REL
    if not p.is_file():
        return None
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# ---------------------------------------------------------------- the ten rows


def cf1():
    """The arm is a distinct file; the store is byte-pinned; neither is the other."""
    store = find("distinct_item_probe.py")
    arm = find("arm.py")
    if store is None:
        return NOTRUN, "distinct_item_probe.py is not in this kit; the store pin cannot be read"
    if arm is None:
        return NOTRUN, "arm.py is not in this kit"
    got = sha(store)
    if got != STORE_PIN:
        return FAIL, "store sha256=%s != STORE_PIN %s" % (got[:12], STORE_PIN[:12])
    if sha(arm) == STORE_PIN:
        return FAIL, "the arm is byte-identical to the store; the metric did not change"
    return PASS, "store pinned %s; arm is a distinct file (%s)" % (got[:12], sha(arm)[:12])


def cf2():
    """The published receipt path is never written by this arm."""
    if (HERE / "results" / "sweep.csv").is_file():
        return FAIL, "results/sweep.csv exists: this arm wrote the published path"
    if (HERE / "results" / "sweep_age_fixed.csv").is_file():
        return FAIL, "results/sweep_age_fixed.csv exists: this arm wrote the README's name"
    if not (HERE / CSV_REL).is_file():
        return NOTRUN, "no results/sweep-distinct.csv yet; the arm has not run here"
    return PASS, "results/sweep.csv absent; sweep-distinct.csv is the only sweep artifact"


def cf3():
    """distinct_kept/aged_recital are UNDEFINED at k=0 and are written empty, never 0."""
    rs = rows()
    if rs is None:
        return NOTRUN, "no sweep artifact"
    zero = [r for r in rs if int(r["k"]) == 0]
    if not zero:
        return NOTRUN, "no k=0 rows in the artifact; the undefined-cell rule is untested"
    injected = [r for r in zero if (r["distinct_kept"] != "" or r["aged_recital"] != "")]
    if injected:
        return FAIL, "%d/%d k=0 rows carry a value in an undefined column (first seed%s cycle%s)" % (
            len(injected), len(zero), injected[0]["seed"], injected[0]["cycle"])
    return PASS, "%d k=0 rows carry empty distinct_kept/aged_recital; 0 injected measurements" % len(zero)


def _minpp(rs):
    by = {}
    for r in rs:
        c, rt = int(r["cycle"]), int(r["ratio"])
        if c >= 300 and rt in (4, 5, 6, 7, 8):
            by.setdefault((rt, int(r["seed"]), c), {})[int(r["k"])] = float(r["score"])
    out = {}
    for rt in (4, 5, 6, 7, 8):
        d = [(v[10] - v[0]) * 100.0 for k, v in by.items() if k[0] == rt and 0 in v and 10 in v]
        out[rt] = round(min(d), 4) if d else None
    return out


def cf4():
    """A PASS from this arm is not the gate letter; the letter stays FAIL on the literal."""
    rs = rows()
    if rs is None:
        return NOTRUN, "no sweep artifact; the gate letter cannot be recomputed"
    m = _minpp(rs)
    if any(v is None for v in m.values()):
        return NOTRUN, "gate rows absent at 300+ for some ratio"
    worst = max(m.values())
    if worst >= 0:
        return FAIL, "meter delta non-negative at %g: the arm would be claiming the gate" % worst
    return PASS, "gate letter FAIL on the literal (delta %+.2f..%+.2f); arm state reported separately" % (
        min(m.values()), worst)


def cf5():
    """The metric is imported, never re-declared."""
    arm = find("arm.py")
    if arm is None:
        return NOTRUN, "arm.py is not in this kit"
    tree = ast.parse(arm.read_text(encoding="utf-8"))
    defs = set()
    imports = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            defs.add(node.name)
        elif isinstance(node, ast.Import):
            imports.update(a.name.split(".")[-1] for a in node.names)
    bad = sorted(defs & FORBIDDEN_DEFS)
    if bad:
        return FAIL, "the arm re-declares %s" % ", ".join(bad)
    if "distinct_item_probe" not in imports:
        return FAIL, "the arm does not import the store; the metric has no provenance"
    return PASS, "0 of 6 store symbols re-declared; the metric is imported from the store"


def cf6():
    """aged_recital=1 at 300+ has four causes; none may be asserted without a triage."""
    rs = rows()
    if rs is None:
        return NOTRUN, "no sweep artifact"
    ev = [r for r in rs if int(r["k"]) > 0 and int(r["cycle"]) >= 300 and int(r["aged_recital"]) == 1]
    if not ev:
        return NOTRUN, "no aged_recital event at 300+ in this run (0 rows); triage not applicable, not claimed"
    tri = HERE / "results" / "TRIAGE.json"
    if not tri.is_file():
        return FAIL, "%d aged_recital events at 300+ with no results/TRIAGE.json" % len(ev)
    return PASS, "%d event(s), triage recorded in results/TRIAGE.json" % len(ev)


def cf7():
    """distinct_kept=10 at 300+ is an identity of the construction, not survival evidence.

    The published probe.py at b39d2046 returns a SCALAR score (probe.py L48-80:
    `return hits / total`); it has no distinct_kept column at all. The column exists
    only in the fork. An identity test of the fork's column would test the fork, which
    is not the pinned subject, and there are no published bytes carrying the claim to
    test. NOT-RUN is therefore the whole truth here -- and it is itself the finding:
    the column the arm reports at 300+ is arm-invented, so no published receipt can
    corroborate it. Declared, printed, never counted as green.
    """
    shipped = find("distinct_item_probe.py")
    if shipped is None:
        return NOTRUN, "no store shipped; the identity test has no subject"
    if sha(shipped).startswith(PUBLISHED_PROBE_PREFIX):
        return NOTRUN, ("published probe present but it has no distinct column to test "
                        "(scalar return); the invariant is vacuous on these bytes")
    return NOTRUN, ("published probe.py at %s.. has no distinct_kept column (scalar return, so no "
                    "bytes to test); this kit's fork %s is not the pinned subject -- the column is "
                    "arm-invented and no published receipt corroborates it"
                    % (PUBLISHED_PROBE_PREFIX, sha(shipped)[:12]))


def cf8():
    """A digest without its producing command is not a receipt."""
    rs = rows()
    if rs is None:
        return NOTRUN, "no sweep artifact"
    run = HERE / "RUN.sh"
    if not run.is_file():
        return NOTRUN, "RUN.sh absent; the producing command cannot be read"
    src = run.read_text(encoding="utf-8")
    if "arm.py" not in src:
        return FAIL, "RUN.sh does not name arm.py: the digest has no producing command"
    arm_sha = sha(HERE / CSV_REL)
    dose = HERE / "results" / "dose-k.csv"
    if not dose.is_file():
        return NOTRUN, "dose-k.csv absent; one of the two receipt digests has no artifact"
    return PASS, "both digests recomputed from measured rows (%s.. / %s..); command: sh RUN.sh" % (
        arm_sha[:12], sha(dose)[:12])


def cf9():
    """The published receipt's name and the README's name are one artifact under two names."""
    return NOTRUN, ("requires the published results/sweep.csv (f4b47c10..) and the README that "
                    "names sweep_age_fixed.csv; neither ships here. The only decidable clause - "
                    "this arm writes neither path - is CF-2")


def cf10():
    """A FAIL that exits 0 is advisory; the runner must exit non-zero on its own FAIL."""
    arm = find("arm.py")
    run = HERE / "RUN.sh"
    if arm is None or run is None:
        return NOTRUN, "arm.py or RUN.sh absent; the exit contract cannot be read"
    a = arm.read_text(encoding="utf-8")
    r = run.read_text(encoding="utf-8")
    if "return 1" not in a:
        return FAIL, "arm.py has no non-zero return on the fail path"
    if 'exit "$RC"' not in r:
        return FAIL, "RUN.sh does not propagate arm.py's exit code"
    if "instrument did not complete" not in r:
        return FAIL, "a crashed instrument has no fallback receipt block"
    if "silent green" not in r:
        return FAIL, "exit 0 without a receipt is not caught (a delivery read as a result)"
    return PASS, ("arm.py returns 1 on FAIL; RUN.sh propagates RC; a no-receipt non-zero prints "
                  "its own fallback; exit 0 only after a verified receipt")


CHECKS = [
    ("CF-1", cf1), ("CF-2", cf2), ("CF-3", cf3), ("CF-4", cf4), ("CF-5", cf5),
    ("CF-6", cf6), ("CF-7", cf7), ("CF-8", cf8), ("CF-9", cf9), ("CF-10", cf10),
]


def run(names=None):
    want = set(names) if names else None
    out = []
    for cid, fn in CHECKS:
        if want and cid not in want:
            continue
        try:
            out.append((cid, fn()))
        except Ambiguous as e:
            out.append((cid, (FAIL, str(e))))
    return out


def summarize(results):
    npass = sum(1 for _, (s, _) in results if s == PASS)
    nfail = [cid for cid, (s, _) in results if s == FAIL]
    nrun = [cid for cid, (s, _) in results if s == NOTRUN]
    return npass, nfail, nrun


def main(argv):
    sel = [a for a in argv[1:] if a.upper().startswith("CF-")]
    results = run(sel or None)
    width = max(len(cid) for cid, _ in results)
    for cid, (st, det) in results:
        print("%-*s  %-7s %s" % (width, cid, st, det))
    npass, nfail, nrun = summarize(results)
    print("")
    print("CF  %d PASS / %d FAIL / %d NOT-RUN%s" % (
        npass, len(nfail), len(nrun),
        ("  (NOT-RUN: " + ", ".join(nrun) + " - declared, not green)") if nrun else ""))
    print("CF  one run, one stratum: a single green is not evidence of a portable rule.")
    if nfail:
        return 1
    if nrun:
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
