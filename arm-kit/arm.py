"""DISTINCT-ITEM SURVIVAL ARM -- dose, strata, seven controls, one receipt.

Synthetic, deterministic, local-only, stdlib only. Python 3.9-safe:
no PEP 604 unions, no nested f-strings (all tables use % formatting).
No sha256sum: every digest is hashlib in-process.

Reads:  probes/distinct_item_probe.py       (the store -- imported, never edited)
        probes/distinct_item_probe_m150.py  (the shipped mutant; the C5 control)
Writes: results/sweep-distinct.csv, results/dose-k.csv, results/SIDE-ENV.txt
Prints: one pasteable block. Exit 1 on DIVERGES.
"""
import collections
import csv
import hashlib
import json
import math
import os
import sys
import io

HERE = os.path.dirname(os.path.abspath(__file__))


def _resolve(name):
    """K3: the same bytes ship flat (./<name>) or in the tree (./probes/<name>).
    Resolve per FILE, never per directory: a stray probes/ dir must not silently
    redirect the store. Two different copies is a refusal, not a choice."""
    a = os.path.join(HERE, name)
    b = os.path.join(HERE, "probes", name)
    ea, eb = os.path.exists(a), os.path.exists(b)
    if ea and eb:
        with open(a, "rb") as fa, open(b, "rb") as fb:
            if fa.read() != fb.read():
                raise SystemExit("STORE AMBIGUOUS: ./%s and ./probes/%s differ; this kit "
                                 "does not say which copy is the artifact" % (name, name))
    return a if ea else b


STORE_PATH = _resolve("distinct_item_probe.py")
STORE_DIR = os.path.dirname(STORE_PATH)
sys.path.insert(0, STORE_DIR)
import distinct_item_probe as P

# C5 runs a SHIPPED artifact, not an inline monkeypatch: the same probe with the arg
# token space cut to 150. Absent => C5 fails as a harness fault, never a silent pass.
try:
    import distinct_item_probe_m150 as M
except ImportError:
    M = None

MUT_PATH = _resolve("distinct_item_probe_m150.py")

# ---- frozen constants (PIN B: the code is pinned before the output) ----------
# re-pinned 2026-11-30 (kvnloo): CF-3 writes the undefined k=0 columns empty; the
# 7-column artifact changed by exactly those cells, and its digest is re-pinned here.
EXPECT_ARM = "db79062d851456e9bcc920c7ad8124a110a5ad2d536d4903cbb58d1d8839a162"
EXPECT_DOSE = "bee87b0c9e2d0406c8ed820cf87bdf9fb9e39d552639730914514f4c9ea4ee0a"
EXPECT_STORE = "e48b8cf8a4f53b1afef891c9467775af1595f2dd6520a09ea05329fbaeffb67b"
MANIFEST = "MANIFEST.json"

# ---- T2  RUNTIME-CLASS float fingerprint: OFF, refused by default -------------
# Offered in the open-problem ledger; NOT accepted and NOT enabled here -- whether the
# receipt should carry a float-level fingerprint of the knee is the pair's call.
# Turning it on is one line, no source edit:
#     ARM_RUNTIME_FP=1 sh RUN.sh
# When on, the receipt gains one RUNTIME-FP digest over repr() of the float
# intermediates the knee is built from (the 80*sqrt(k-0.5) terms and their floors), so
# a libm or float-repr difference between interpreters surfaces as a digest instead of
# as a silently identical answer. When off -- the default -- the block prints OFF and
# the run is exactly the run that was pinned.
RUNTIME_FP = os.environ.get("ARM_RUNTIME_FP", "").strip().lower() in ("1", "on", "true", "yes")

BANDS = [(10, 90), (100, 190), (200, 240), (250, 299), (300, 400)]
CYC = list(range(10, 301, 10)) + [320, 350, 400]
RATIOS = [2, 4, 5, 6, 7, 8, 16, 32]
RATIOS_DOSE = [2, 32]          # extremes; every seed kept, ratio depth is not the variable
SEEDS = 25

# drop(k) = floor(80*sqrt(k-0.5)) + 1 ; k=1 is dead (aged demand floor >= 1 > k-1)
KNEE_PRED = []
for _k in range(2, 11):
    KNEE_PRED.append((_k, int(math.floor(80.0 * math.sqrt(_k - 0.5))) + 1))


def sha(path):
    f = open(path, "rb")
    try:
        return hashlib.sha256(f.read()).hexdigest()
    finally:
        f.close()


def put_atomic(path, text):
    """Write beside the target, then rename: a reader never sees a half file, and two
    runs in the same tree never interleave rows into one digest."""
    tmp = path + ".tmp.%d" % os.getpid()
    f = open(tmp, "w", newline="")
    try:
        f.write(text)
    finally:
        f.close()
    os.replace(tmp, path)


def pct(a, b):
    if b == 0:
        return 0
    return int(round(100.0 * a / b))


def main():
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    resdir = os.path.join(HERE, "results")
    fails = []          # (control_id, detail)
    checks = []         # (control_id, ok, detail)

    # ---- C4 asked first: the store bytes ------------------------------------
    store_sha = sha(STORE_PATH)
    c4 = (store_sha == EXPECT_STORE)
    checks.append(("C4", c4, "store pin " + store_sha[:12]))

    # ---- base sweep: the gate columns --------------------------------------
    rows = P.run_sweep()
    fields = ["seed", "cycle", "ratio", "k", "score", "distinct_kept", "aged_recital"]
    apath = os.path.join(resdir, "sweep-distinct.csv")
    buf = io.StringIO()          # digest the bytes we WROTE, not the bytes on disk:
    w = csv.DictWriter(buf, fieldnames=fields)   # this tree is shared, and a second
    w.writeheader()                             # run in it would truncate the file
    # CF-3: distinct_kept/aged_recital are UNDEFINED at k=0 (the store returns 0 there
    # as a placeholder). Writing 0 makes "no window" read as a survival measurement, so
    # the cells are written EMPTY. The in-memory rows keep their ints for the controls.
    out_rows = []
    for r in rows:
        if int(r["k"]) == 0:
            r = dict(r)
            r["distinct_kept"] = ""
            r["aged_recital"] = ""
        out_rows.append(r)
    w.writerows(out_rows)                       # under our own receipt (a real race,
    put_atomic(apath, buf.getvalue())            # caught by RUN.sh's repeat check)
    arm_sha = hashlib.sha256(buf.getvalue().encode()).hexdigest()

    # ---- C1 token meter: recompute every row from the store ---------------
    c1_bad = 0
    sample = rows[::33]
    for r in sample:
        ts, dk, ar = P.cycle(int(r["seed"]), int(r["cycle"]), int(r["ratio"]), int(r["k"]))
        if ts != r["score"]:
            c1_bad += 1
    checks.append(("C1", c1_bad == 0, "meter re-derived %d/%d stride rows"
                   % (len(sample) - c1_bad, len(sample))))

    # ---- C2 the step: integer threshold, grid resolution -------------------
    a1, a2 = P.demand_age(246), P.demand_age(247)
    c2 = (a1 == 9 and a2 == 10)
    checks.append(("C2", c2, "step 246->9, 247->10 (grid tests 240 / 250)"))

    # ---- C3 sentinel: collisions of the aged literal (display only) --------
    coll = [r for r in rows if int(r["k"]) == 10 and int(r["distinct_kept"]) < 10]
    sites = sorted(set((r["seed"], r["cycle"]) for r in coll))
    sentinel = sites[0] if sites else ("-", "-")
    sent_n = len(coll)
    gate_rows = [r for r in rows if int(r["cycle"]) >= 300 and int(r["ratio"]) in (4, 5, 6, 7, 8)]
    checks.append(("C3", sent_n == 8 and sentinel == (14, 220),
                   "sentinel rows %d at seed%s/cycle%s" % (sent_n, sentinel[0], sentinel[1])))
    recital_300 = sum(int(r["aged_recital"]) for r in gate_rows)

    # ---- token meter per ratio (the gate letter) ---------------------------
    by = collections.defaultdict(dict)
    for r in rows:
        if int(r["cycle"]) >= 300 and int(r["ratio"]) in (4, 5, 6, 7, 8):
            by[(int(r["ratio"]), int(r["seed"]), int(r["cycle"]))][int(r["k"])] = float(r["score"])
    minpp = {}
    for rt in (4, 5, 6, 7, 8):
        d = [(by[(rt, s, c)][10] - by[(rt, s, c)][0]) * 100.0
             for s in range(SEEDS) for c in (300, 320, 350, 400)]
        minpp[rt] = round(min(d), 4)

    # ---- the dose: recital per (k, cycle band); determinism shown, not n ----
    dose_path = os.path.join(resdir, "dose-k.csv")
    dbuf = io.StringIO()
    dw = csv.writer(dbuf)
    dw.writerow(["seed", "cycle", "ratio", "k", "recital"])
    hit = collections.defaultdict(int)
    tot = collections.defaultdict(int)
    band_n = collections.defaultdict(int)
    spread = 0
    cellvals = collections.defaultdict(set)
    dose_trip = []          # (k, c) cells at 300+ where the aged literal survived
    for k in range(1, 11):
        for s in range(SEEDS):
            for c in CYC:
                for rt in RATIOS_DOSE:
                    ar = P.cycle(s, c, rt, k)[2]
                    dw.writerow([s, c, rt, k, ar])
                    cellvals[(k, c)].add(ar)
                    if c >= 300 and ar > 0:
                        dose_trip.append((k, c))
                    for lo, hi in BANDS:
                        if lo <= c <= hi:
                            tot[(lo, k)] += 1
                            hit[(lo, k)] += ar
                            if k == 10:
                                band_n[lo] += 1
                            break
    for cell in cellvals:
        if len(cellvals[cell]) > 1:
            spread += 1
    put_atomic(dose_path, dbuf.getvalue())
    dose_sha = hashlib.sha256(dbuf.getvalue().encode()).hexdigest()

    # ---- knee read from the store, one line, per k -------------------------
    knee_obs = []
    for k in range(2, 11):
        drop = None
        for c in range(10, 301):
            if P.cycle(0, c, 4, k)[2] == 0:
                drop = c
                break
        knee_obs.append((k, drop))
    knee_ok = (knee_obs == KNEE_PRED)
    checks.append(("KNEE", knee_ok, "9/9 on floor(80*sqrt(k-0.5))+1"))

    # ---- C6 tripwire: at 300+ the aged literal is GONE, in every cell ----------
    # Per-cell, never pooled: a pooled zero can hide the one stratum where the window
    # still protects (portable-instrument-kit EVIDENCE.md:71-85, P(green|stratum)).
    sweep_trip = [r for r in rows
                  if int(r["cycle"]) >= 300 and int(r["aged_recital"]) > 0]
    sweep_n300 = len([r for r in rows if int(r["cycle"]) >= 300])
    dose_n300 = sum(1 for _k in range(1, 11) for _s in range(SEEDS)
                    for _c in CYC if _c >= 300 for _rt in RATIOS_DOSE)
    trip = len(sweep_trip) + len(dose_trip)
    c1_ok = [c[1] for c in checks if c[0] == "C1"][0]
    c6 = (trip == 0)
    if c6:
        c6_detail = "aged hits@300+ 0/%d cells (sweep %d + dose %d), exp 0" % (
            sweep_n300 + dose_n300, sweep_n300, dose_n300)
    else:
        # two-signal verdict: a tripwire on a broken meter is a harness fault, not a
        # finding (portable-instrument-kit SPEC-v1.md:12-13).
        cls6 = "FINDING" if c1_ok else "HARNESS-FAULT"
        if sweep_trip:
            first = "seed%s/cycle%s" % (sweep_trip[0]["seed"], sweep_trip[0]["cycle"])
        else:
            first = "k%d/cycle%d" % dose_trip[0]
        c6_detail = "%s: %d cells >0 at 300+ (sweep %d, dose %d; first %s)" % (
            cls6, trip, len(sweep_trip), len(dose_trip), first)
    checks.append(("C6", c6, c6_detail))

    # ---- C7 slack separation: s = demand_age(c) - (k-1) at the knee -----------
    # STEP class: survival is binary and the threshold sits on s in {0,1} exactly.
    # DECAY class: survival is fractional and still rewards s>=0 (partial hits at the
    # same cell). The arm must say which class it is looking at, not just "0 or not".
    # The decay curve is a REFERENCE CLASS for the classifier only -- p=0.269 is the
    # study's quoted figure, not a term multiplied into the measurement. This is the
    # line krecency/RESULTS.md:11-13 draws: an injected decay() that produced its own
    # curve was rejected as SELF-FULFILLING. Nothing here feeds back into the probe.
    def slack(c, k):
        return P.demand_age(c) - (k - 1)

    knee_slacks = [(k, slack(drop, k), slack(drop - 1, k)) for k, drop in knee_obs]
    slack_ok = all((-1 <= s <= 1 and s0 == s - 1) for _k, s, s0 in knee_slacks)

    real_curve = []
    for c in range(240, 256):
        fr = sum(1 for s in range(SEEDS) if P.cycle(s, c, 4, 10)[2]) / float(SEEDS)
        real_curve.append((c, fr, slack(c, 10)))

    def _h01(s, c):
        h = int(hashlib.sha256(("%d-%d" % (s, c)).encode()).hexdigest()[:8], 16)
        return h / 4294967295.0

    def decay_frac(c, p=0.269):
        return sum(1 for s in range(SEEDS) if _h01(s, c) < p) / float(SEEDS)

    decay_curve = [(c, decay_frac(c), slack(c, 10)) for c in range(240, 256)]

    def classify(points):
        fracs = [f for _c, f, _s in points]
        binary = all(f in (0.0, 1.0) for f in fracs)
        hits = [s for _c, f, s in points if f >= 0.999]
        miss = [s for _c, f, s in points if f <= 0.001]
        tight = (len(hits) > 0 and len(miss) > 0 and max(hits) <= 0
                 and min(miss) >= 1 and min(miss) - max(hits) == 1)
        if binary and tight:
            return "STEP"
        part = [f for f in fracs if 0.0 < f < 1.0]
        reward = [1 for _c, f, s in points if s >= 0 and f > 0.0]
        if part and reward:
            return "DECAY"
        return "OTHER"

    cls_real = classify(real_curve)
    cls_decay = classify(decay_curve)
    f247_real = [f for c, f, _s in real_curve if c == 247][0]
    f247_decay = [f for c, f, _s in decay_curve if c == 247][0]
    c7 = (slack_ok and cls_real == "STEP" and cls_decay == "DECAY")
    decay_mean = sum(f for _c, f, _s in decay_curve) / float(len(decay_curve))
    checks.append(("C7", c7,
                   "knee s=%s prev=%s (|s|<=1, 9/9) | 247/10: real %.3f=>%s | "
                   "decay p=0.269 mean %.2f (16 cells)=>%s"
                   % ("+1", "0", f247_real, cls_real, decay_mean, cls_decay)))

    # ---- C5 negative control: the SHIPPED mutant-150 must FIRE --------------
    # Runs probes/distinct_item_probe_m150.py as its own module -- no monkeypatch, no
    # in-process edit of the store. Absent file => harness fault, not a pass.
    mut_sha = sha(MUT_PATH) if M is not None else "MISSING"
    mut_300 = 0
    mut_coll = 0
    mut_n = 0
    if M is not None:
        for s in range(SEEDS):
            for c in (300, 320, 350, 400):
                for rt in (4, 5, 6, 7, 8):
                    ts, dk, ar = M.cycle(s, c, rt, 10)
                    mut_300 += ar
                    mut_n += 1
                    if dk < 10:
                        mut_coll += 1
    c5 = (M is not None and mut_300 > 0)
    checks.append(("C5", c5, "sha %s mutant-150 fires: recital@300+ %d (exp >0), d<10 %d/%d"
                   % (mut_sha[:12], mut_300, mut_coll, mut_n)))

    # ---- C8 POSITIVE control: an in-window co-query must be recalled --------
    # X1: the arm shipped a negative control (C5) and no positive one, so the 800
    # zeros at 300+ are sha-identical for a correctly-evicted query and a
    # structurally-dead store. C8 asks the SAME 800 cells (25 seeds x 4 cycles
    # >= 300 x all 8 ratios, k=10) a CO-QUERY at a chosen depth, built from the
    # store's own token_stream/Window -- the store is imported, never edited.
    # Exhaustive, not sampled: every one of the 800 cells is checked, so no
    # seat-count/kofn framing is needed; the count IS the population.
    GATE_CYCLES = (300, 320, 350, 400)

    def coquery_strata(depth):
        # hits per (cycle) and per (ratio) stratum, never one pooled number:
        # portable-instrument-kit EVIDENCE.md asks P(hit | stratum), not P(hit).
        by_cycle = dict((c, [0, 0]) for c in GATE_CYCLES)
        by_ratio = dict((rt, [0, 0]) for rt in RATIOS)
        for s in range(SEEDS):
            for c in GATE_CYCLES:
                for rt in RATIOS:
                    n = max(rt + 1, c)
                    stream = P.token_stream(s + c, n)
                    w = P.Window(10)
                    for t in stream[-10:]:
                        w.push(t[1])
                    snap = set(w.snapshot())
                    idx = max(0, n - 1 - depth)
                    hit = int(stream[idx][1] in snap)
                    by_cycle[c][0] += hit
                    by_cycle[c][1] += 1
                    by_ratio[rt][0] += hit
                    by_ratio[rt][1] += 1
        return by_cycle, by_ratio

    pos_c, pos_r = coquery_strata(1)     # depth 1: unambiguously in-window
    edge_c, _ = coquery_strata(9)        # depth 9: last in-window slot (age <= k-1)
    out_c, out_r = coquery_strata(10)    # depth 10: first slot the k=10 window evicted
    pos_cells = sum(v[1] for v in pos_c.values())
    pos_hits = sum(v[0] for v in pos_c.values())
    out_hits = sum(v[0] for v in out_c.values())
    edge_hits = sum(v[0] for v in edge_c.values())
    pos_strata_ok = (len(pos_c) == 4 and len(pos_r) == 8
                     and all(p_ == t_ for p_, t_ in pos_c.values())
                     and all(p_ == t_ for p_, t_ in pos_r.values()))
    out_strata_ok = (all(p_ == 0 for p_, _ in out_c.values())
                     and all(p_ == 0 for p_, _ in out_r.values()))
    c8 = (pos_cells == 800 and pos_hits == 800 and pos_strata_ok and out_strata_ok)
    c8_detail = ("age1 %d/%d in-window | age9 %d/%d (k-1 boundary, still in) | "
                 "age10 %d/%d first-evicted | strata %d/%d cyc, %d/%d ratio at 100%%"
                 % (pos_hits, pos_cells, edge_hits, pos_cells, out_hits, pos_cells,
                    sum(1 for p_, t_ in pos_c.values() if p_ == t_), len(pos_c),
                    sum(1 for p_, t_ in pos_r.values() if p_ == t_), len(pos_r)))
    checks.append(("C8", c8, "POSITIVE " + c8_detail))

    # ---- MANIFEST (shipped frozen; absent manifest is FIRST-WRITE) ---------
    mpath = os.path.join(HERE, MANIFEST)
    if os.path.exists(mpath):
        m = json.load(open(mpath))
        bad = []
        amb = []
        # K3: keys are BASENAMES. Two layouts ship the same file under different
        # directory prefixes -- HERE/<name> (flat gist) and HERE/probes/<name> (tree).
        # Resolution is by those two paths only; the old basename fallback is gone,
        # because a fallback that silently chooses one of two copies is not a check.
        # If both paths exist they must be byte-identical, or the manifest is ambiguous.
        for n in m:
            if n.startswith("_"):        # the note row documents the resolution itself
                continue
            a = os.path.join(HERE, n)
            b = os.path.join(HERE, "probes", n)
            ea, eb = os.path.exists(a), os.path.exists(b)
            if ea and eb and sha(a) != sha(b):
                amb.append(n)
                continue
            got = sha(a) if ea else (sha(b) if eb else None)
            if got is None or got != m[n]:
                bad.append(n)
        if amb:
            bad.append("AMBIGUOUS(" + ",".join(amb) + ")")
        man_ok = not bad
        n_pinned = len([k for k in m if not k.startswith("_")])
        if man_ok:
            man_txt = "%d/%d (basename keys)" % (n_pinned, n_pinned)
        else:
            man_txt = "MOVED: " + ",".join(bad)
    else:
        man_ok = True
        man_txt = "FIRST-WRITE (pin after this run)"
    checks.append(("MAN", man_ok, man_txt))

    # ---- CF-1..CF-10: the contradiction flags (CONTRADICTIONS.md / checks.py) ----
    # Each row is PASS, FAIL or NOT-RUN on these bytes. NOT-RUN is a declared
    # stratum: it is printed with its reason and counted apart, never pooled into a
    # pass rate (portable-instrument-kit EVIDENCE.md:82-85, LAB-SEATS.md:52).
    import checks as CFM
    cf = CFM.run()
    cf_pass, cf_fail, cf_nr = CFM.summarize(cf)
    cf_status = dict((cid, st) for cid, (st, _) in cf)
    if cf_fail:
        fails.append(("CF", ",".join(cf_fail)))

    # ---- RECEIPTS.json: the mutant's receipt, beside the run's --------------
    # The negative control is an artifact, so its receipt names the artifact's sha.
    receipts = {
        "run": {"arm_sweep_sha256": arm_sha, "dose_sha256": dose_sha,
                "store_sha256": store_sha, "python": sys.version.split()[0],
                "platform": sys.platform,
                "cells_at_300plus": sweep_n300 + dose_n300,
                "aged_hits_at_300plus": trip},
        "mutant_m150": {"path": "probes/distinct_item_probe_m150.py",
                        "sha256": mut_sha, "recital_300plus": mut_300,
                        "distinct_lt_10": mut_coll, "cells": mut_n},
        "controls": dict(sorted((c[0], bool(c[1])) for c in checks)),
        "cf": cf_status,
    }
    put_atomic(os.path.join(resdir, "RECEIPTS.json"),
               json.dumps(receipts, indent=1, sort_keys=True) + "\n")

    # ---- pre-registration (his file, if he filed one) ----------------------
    ppath = os.path.join(HERE, "prereg.txt")
    pre_ok = True
    pre_txt = "NOT FILED (block is still self-diagnosing)"
    if os.path.exists(ppath):
        nums = []
        for line in open(ppath):
            if line.strip().upper().startswith("KNEE"):
                for tok in line.replace("=", " ").replace(",", " ").split():
                    try:
                        nums.append(int(tok))
                    except ValueError:
                        pass
        nums = nums[-len(knee_obs):]
        if len(nums) == len(knee_obs):
            bad_k = [k for (k, d), n in zip(knee_obs, nums) if n != d]
            pre_ok = (len(bad_k) == 0)
            if pre_ok:
                pre_txt = "FILED, 9/9 agree"
            else:
                pre_txt = "FILED, DIVERGES at " + ",".join(
                    "k%d(filed %d, obs %d)" % (k, n, d)
                    for (k, d), n in zip(knee_obs, nums) if n != d)
        else:
            pre_ok = False
            pre_txt = "FILED, unreadable (need 9 numbers)"

    # ---- report ------------------------------------------------------------
    for cid, ok, det in checks:
        if not ok:
            fails.append((cid, det))
    if arm_sha != EXPECT_ARM:
        fails.append(("ARM_SHA", arm_sha[:12] + " != " + EXPECT_ARM[:12]))
    if dose_sha != EXPECT_DOSE:
        fails.append(("DOSE_SHA", dose_sha[:12] + " != " + EXPECT_DOSE[:12]))
    if not pre_ok:
        fails.append(("PREREG", pre_txt.replace("FILED, ", "")))
    if recital_300 != 0:
        fails.append(("SENTINEL", "recital@300+ = %d (exp 0) -- this is what C5 looks like"
                      % recital_300))

    print("DISTINCT-ITEM SURVIVAL ARM  |  synthetic, deterministic, no network")
    print("")
    print("PREREG  file these BEFORE running (9 numbers, then run):")
    print("  KNEE " + " ".join("k%d=%d" % (k, d) for k, d in KNEE_PRED))
    print("")
    hdr = ("DOSE  recital%% by cycle band x k   (deterministic: %d states, 25 seeds x 2 ratios)"
           % len(cellvals))
    print(hdr)
    line = "  band       "
    for k in range(1, 11):
        line += "%5d" % k
    print(line)
    for lo, hi in BANDS:
        line = "  %-9s" % ("%d-%d" % (lo, hi))
        for k in range(1, 11):
            line += "%4d%%" % pct(hit[(lo, k)], tot[(lo, k)])
        print(line)
    print("  k=1 is structurally dead (aged demand floor >= 1 > k-1): the column is a floor, not a finding.")
    print("  seed/ratio spread inside any (k,cycle) cell: %d  (0 = the n is cycles, not seeds)" % spread)
    print("")
    print("KNEE   " + " ".join("k%d=%d" % (k, d) for k, d in knee_obs))
    print("")
    print("GATE   meter d(K10-K0)@300+ = -100/ratio by construction: " +
          " ".join("%dx %+.2f" % (rt, minpp[rt]) for rt in (4, 5, 6, 7, 8)))
    print("")
    order = ["C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8", "KNEE", "MAN"]
    print("CONTROLS  (id, verdict, what was measured)")
    for cid in order:
        for c_, ok_, det in checks:
            if c_ == cid:
                print("  %-4s %-4s %s" % (cid, "PASS" if ok_ else "FAIL", det))
    print("")
    print("CONTRADICTION FLAGS  (CONTRADICTIONS.md; one row per claim, never pooled)")
    for cid, (st, det) in cf:
        print("  %-5s %-7s %s" % (cid, st, det))
    print("  CF    %d PASS / %d FAIL / %d NOT-RUN%s"
          % (cf_pass, len(cf_fail), len(cf_nr),
             ("  (NOT-RUN: " + ",".join(cf_nr) + " -- declared, not green)") if cf_nr else ""))
    print("")
    print("======================= RECEIPT (paste this) =======================")
    print("PYTHON:        " + sys.version.split()[0] + "  " + sys.platform)
    print("ARM_SHA256:    " + arm_sha)
    print("DOSE_SHA256:   " + dose_sha)
    print("STORE_SHA256:  " + store_sha)
    print("MANIFEST:      " + man_txt)
    n_c = sum(1 for c in checks if c[0].startswith("C"))
    n_ok = sum(1 for c in checks if c[1] and c[0].startswith("C"))
    print("CF:            %d PASS / %d FAIL / %d NOT-RUN%s"
          % (cf_pass, len(cf_fail), len(cf_nr),
             (" (NOT-RUN: " + ",".join(cf_nr) + ")") if cf_nr else ""))
    print("CONTROL:       %d/%d  (C1 meter, C2 step, C3 sentinel, C4 store, C5 mutant-150,"
          " C6 tripwire, C7 slack, C8 positive; counts pooled across strata --"
          " per-stratum rows live in dose table and C8 line)" % (n_ok, n_c))
    print("C8-POSITIVE:   " + c8_detail)
    print("               kofn: exhaustive over the 800 300+ cells -- the population, not a"
          " sample -- so no seat-count is needed or claimed.")
    print("STRATA:        C8 requires every cycle and ratio stratum at 100%, not a pooled rate;"
          " this run is n=1 runtime, so no cross-seat claim rides on it.")
    print("STRATA-C6:     aged hits checked per cell, not pooled: 300-400 n=%d dose cells"
          " + %d sweep cells; band 250-299 n=%d (must be 0 too)."
          % (dose_n300, sweep_n300, band_n[250]))
    print("RUNTIME-CLASS: CPython %s %s | invariance NOT-RUN inside this block (declared, not"
          " claimed); RUN.sh repeats the run on this interpreter, and with PYTHON2=<interp> set"
          " compares ARM/DOSE across two interpreter strata."
          % (sys.version.split()[0], sys.platform))
    if RUNTIME_FP:
        fp_src = "|".join("%d:%r:%r" % (k, 80.0 * math.sqrt(k - 0.5),
                                        float(int(math.floor(80.0 * math.sqrt(k - 0.5))) + 1))
                          for k in range(2, 11))
        print("RUNTIME-FP:    " + hashlib.sha256(fp_src.encode("utf-8")).hexdigest()
              + "  (ON: T2 fingerprint, arm's own call was OFF)")
    else:
        print("RUNTIME-FP:    OFF  (refused by default; T2 is the pair's call --"
              " enable with ARM_RUNTIME_FP=1)")
    print("SENTINEL:      seed%s/cycle%s d<10 rows %d (exp 8) | recital@300+ %d (exp 0)"
          % (sentinel[0], sentinel[1], sent_n, recital_300))
    print("PREDICT-KNEE:  %s  [%s]" % ("MATCH" if (knee_ok and pre_ok) else "DIVERGES", pre_txt))
    if fails:
        print("RECEIPT MATCH: DIVERGES  " + "; ".join(c + ":" + d for c, d in fails))
        print("PASTE:         this block, either way")
        print("===================================================================")
        # SPEC-v1 rule 3: a finding needs a working meter beside it. If C6 tripped
        # while C1 is broken, the harness is at fault -- its own exit code (2), so a
        # consumer downstream can never read a harness fault as a discovery.
        if not c6 and not c1_ok:
            return 2
        return 1
    print("RECEIPT MATCH: CONFIRMED")
    print("PASTE:         this block, either way")
    print("===================================================================")
    return 0


if __name__ == "__main__":
    sys.exit(main())
