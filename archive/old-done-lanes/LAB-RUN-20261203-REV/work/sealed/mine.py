#!/usr/bin/env python3
"""K-THEOREM MINING 20261202 — real-session trace miner + additive real-trace re-cut.
Read-only on the corpus (state.db opened mode=ro). Writes only under scratch/kmining.
Author: K-theorem mining team subagent, RFC 143379 study.
"""
import sqlite3, json, re, math, statistics, collections, os, sys, hashlib, datetime

DB_URI = "file:/root/.hermes/state.db?mode=ro"
SID = "20261128_002902_d1e21915"
OUT = "/root/.hermes/cache/scratch/kmining"
os.makedirs(OUT, exist_ok=True)

try:
    con = sqlite3.connect(DB_URI, uri=True)
except sqlite3.OperationalError:
    con = sqlite3.connect("/root/.hermes/state.db")
con.row_factory = sqlite3.Row

sess = dict(con.execute("SELECT * FROM sessions WHERE id=?", (SID,)).fetchone())
msgs = [dict(r) for r in con.execute(
    "SELECT id, role, content, tool_calls, tool_name, timestamp, token_count, active, "
    "compacted, _compressed_summary FROM messages WHERE session_id=? ORDER BY id", (SID,))]
N = len(msgs)

# ---------- basic stats ----------
roles = collections.Counter(m["role"] for m in msgs)
compacted_flags = collections.Counter(m["role"] for m in msgs if m["compacted"])
active_flags = collections.Counter(m["role"] for m in msgs if m["active"])
tokens_in_messages = sum(m["token_count"] or 0 for m in msgs)
ts = [m["timestamp"] for m in msgs if m["timestamp"]]
t_first, t_last = min(ts), max(ts)
dur_s = sess["ended_at"] - sess["started_at"]
dur_msg_s = t_last - t_first

# ---------- tool call parsing ----------
def parse_calls(tc_json):
    if not tc_json:
        return []
    try:
        arr = json.loads(tc_json)
    except Exception:
        return []
    out = []
    for c in arr:
        fn = c.get("function", {}) if isinstance(c, dict) else {}
        name = fn.get("name")
        args_s = fn.get("arguments")
        try:
            args = json.loads(args_s) if isinstance(args_s, str) else (args_s or {})
        except Exception:
            args = {}
        if name in ("tool_call", "tool_call_batch", "tool_call_bulk"):
            subs = args.get("calls") or []
            for sub in subs:
                sname = sub.get("name")
                sargs = sub.get("arguments") or {}
                if isinstance(sargs, str):
                    try:
                        sargs = json.loads(sargs)
                    except Exception:
                        sargs = {}
                out.append((sname, sargs))
        else:
            out.append((name, args))
    return out

calls = []  # (msgid, ts, ordinal, name, args)
for i, m in enumerate(msgs):
    if m["role"] == "assistant" and m["tool_calls"]:
        for name, args in parse_calls(m["tool_calls"]):
            if name:
                calls.append((m["id"], m["timestamp"], i, name, args))

call_names = collections.Counter(c[3] for c in calls)
tool_result_names = collections.Counter(
    m["tool_name"] for m in msgs if m["role"] == "tool" and m["tool_name"])

# ---------- retrieval demand stream + real per-item ages ----------
RETRIEVAL = {"read_file", "session_search", "memory", "search_files", "skill_view", "skill_manage"}
NAMED = {"read_file", "session_search", "memory"}   # the theorem's named read/session_search/memory

def item_key(name, args):
    if not isinstance(args, dict):
        return (name, str(args)[:80])
    for k in ("path", "query", "pattern", "name", "target", "action", "doc_name"):
        if k in args and args[k] is not None:
            return (name, str(args[k])[:160])
    return (name, hashlib.sha1(json.dumps(args, sort_keys=True, default=str).encode()).hexdigest()[:16])

demands = [c for c in calls if c[3] in RETRIEVAL]
named_demands = [c for c in calls if c[3] in NAMED]

def age_analysis(demand_list, label):
    last_ordinal, last_id, last_ts = {}, {}, {}
    ages_cycles, ages_ids, ages_seconds = [], [], []
    for didx, (mid, mts, ordi, name, args) in enumerate(demand_list):
        key = item_key(name, args)
        if key in last_ordinal:
            ages_cycles.append(didx - last_ordinal[key])       # demands since last served
            ages_ids.append(mid - last_id[key])               # message-id delta (real cycle number)
            ages_seconds.append(max(0.0, mts - last_ts[key]))
        last_ordinal[key] = didx
        last_id[key] = mid
        last_ts[key] = mts
    return {"label": label, "n_demands": len(demand_list),
            "n_revisit": len(ages_cycles),
            "ages_cycles": ages_cycles, "ages_ids": ages_ids, "ages_seconds": ages_seconds}

def stats(a):
    if not a:
        return {}
    s = sorted(a)
    def q(p):
        return s[min(len(s)-1, int(round(p*(len(s)-1))))]
    return {"n": len(s), "min": s[0], "p25": q(.25), "median": q(.50),
            "mean": round(statistics.mean(s), 3), "p75": q(.75), "p90": q(.90),
            "p95": q(.95), "p99": q(.99), "max": s[-1],
            "fano": round(statistics.pvariance(s)/statistics.mean(s), 3) if statistics.mean(s) else None}

age_named = age_analysis(named_demands, "read_file+session_search+memory")
age_all = age_analysis(demands, "all retrieval tools")
age_named_st = stats(age_named["ages_cycles"])
age_all_st = stats(age_all["ages_cycles"])

# real age distribution of the *stream* (age of compacted messages at each boundary)
# secondary proxy: ages of all messages at compaction boundaries
comp_rows = []
for m in msgs:
    c = m["content"] or ""
    if ("CONTEXT COMPACTION" in c or "PRIOR CONTEXT" in c or "compacted message" in c):
        nums = re.findall(r"The (\d+) compacted message", c)
        comp_rows.append({"id": m["id"], "ts": m["timestamp"], "role": m["role"],
                          "bytes": len(c), "compacted_n": int(nums[0]) if nums else None,
                          "head": c[:60].replace("\n", " ")})
# keep only genuine handoff rows (with compacted_n or the canonical marker)
handoffs = [r for r in comp_rows if r["compacted_n"] is not None or "CONTEXT COMPACTION" in r["head"] or "PRIOR CONTEXT" in r["head"]]
# dedupe on id
seen = set(); handoffs = [r for r in handoffs if not (r["id"] in seen or seen.add(r["id"]))]
handoffs.sort(key=lambda r: r["id"])

# windows between handoff boundaries
bounds = [0] + [r["id"] for r in handoffs] + [msgs[-1]["id"] + 1]
windows = []
for w in range(len(bounds)-1):
    lo, hi = bounds[w], bounds[w+1]
    wm = [m for m in msgs if lo <= m["id"] < hi]
    wd = [c for c in demands if lo <= c[0] < hi]
    wkeys = [item_key(c[3], c[4]) for c in wd]
    distinct = len(set(wkeys))
    reread = sum(1 for i, k in enumerate(wkeys) if k in set(wkeys[:i]))
    windows.append({"window": w, "lo": lo, "hi": hi, "n_messages": len(wm),
                    "n_retrieval": len(wd), "distinct_items": distinct,
                    "rereads_in_window": reread,
                    "compacted_rows": sum(1 for m in wm if m["compacted"])})

# demand shape (Hawkes / Poisson diagnostics) — on all retrieval demands
def demand_shape(demand_list, width=40):
    ids = [c[0] for c in demand_list]
    gaps_ids = [ids[i+1]-ids[i] for i in range(len(ids)-1)]
    tsx = [c[1] for c in demand_list]
    gaps_s = [max(0.0, tsx[i+1]-tsx[i]) for i in range(len(tsx)-1)]
    # burst ratio rho: windows of `width` message-ids; burst = count >= 2x mean
    lo, hi = min(ids), max(ids)
    nb = max(1, int((hi-lo)/width)+1)
    counts = [0]*nb
    for x in ids:
        counts[min(nb-1, int((x-lo)/width))] += 1
    mean_c = statistics.mean(counts)
    burst = [c for c in counts if c >= 2*mean_c] if mean_c else []
    nonburst = [c for c in counts if c < 2*mean_c] if mean_c else []
    rho = (statistics.mean(burst)/statistics.mean(nonburst)) if burst and nonburst and statistics.mean(nonburst) else None
    return {"n": len(ids), "gaps_ids_fano": round(statistics.pvariance(gaps_ids)/statistics.mean(gaps_ids),3) if gaps_ids else None,
            "gaps_ids_cv": round(statistics.pstdev(gaps_ids)/statistics.mean(gaps_ids),3) if gaps_ids else None,
            "gaps_seconds_cv": round(statistics.pstdev(gaps_s)/statistics.mean(gaps_s),3) if gaps_s and statistics.mean(gaps_s) else None,
            "gaps_ids_median": statistics.median(gaps_ids) if gaps_ids else None,
            "gaps_ids_mean": round(statistics.mean(gaps_ids),3) if gaps_ids else None,
            "gaps_ids_max": max(gaps_ids) if gaps_ids else None,
            "rho_burst": round(rho,3) if rho else None,
            "n_burst_windows": len(burst), "n_windows": nb}

shape_named = demand_shape(named_demands)
shape_all = demand_shape(demands)

# ---------- additive REAL-TRACE RE-CUT (corrected read: kept U snap; real ages) ----------
# import the published probe cold (READ ONLY)
sys.path.insert(0, "/root/.hermes/cache/scratch/kread-gate-cold/probes")
import probe as P

REAL_AGES = [int(a) for a in age_named["ages_cycles"] if a > 0] or [1]
SEEDS, CYCLES, RATIOS = 25, list(range(10,301,10))+[320,350,400], [2,4,5,6,7,8,16,32]
LETTER_C, LETTER_R = 300, [4,5,6,7,8]

def real_age_for(seed, c, r, k):
    """Deterministic real-age draw from the mined distribution (no formula)."""
    h = int(hashlib.sha256(f"{seed}|{c}|{r}|{k}".encode()).hexdigest(), 16)
    return REAL_AGES[h % len(REAL_AGES)]

def corrected_cell(seed, c, r, k):
    n = max(r+1, c)
    stream = P.token_stream(seed+c, n)
    budget = max(1, n//r)
    kept, dropped = P.compress_cut(stream, budget)
    age = real_age_for(seed, c, r, k)
    idx = max(0, n-1-age)
    lit = stream[idx][1]
    if k == 0:
        return 1.0/r, {"age": age, "in_snap": False, "in_kept": False, "recovered": 1.0/r}
    snap = [t[1] for t in stream[-k:]]
    in_snap = lit in snap
    in_kept = lit in [t[1] for t in kept]
    recovered = 1.0 if (in_snap or in_kept) else 0.0
    # snap-only arm (the Asymmetric-Floor bug), for comparison
    snap_only = 1.0 if in_snap else 0.0
    return recovered, {"age": age, "in_snap": in_snap, "in_kept": in_kept,
                       "recovered": recovered, "snap_only": snap_only}

# letter outcome at K=10 corrected + snap-only, and per-K certification sweep
def letter_for(k):
    deltas, snap_deltas, margins, ages = [], [], [], []
    for s in range(SEEDS):
        for c in CYCLES:
            if c < LETTER_C: continue
            for r in LETTER_R:
                floor = 1.0/r
                corr, info = corrected_cell(s, c, r, k)
                deltas.append(corr - floor)
                snap_deltas.append((1.0 if (info["in_snap"]) else 0.0) - floor)
                margins.append(1.0 if (info["in_snap"] and not info["in_kept"]) else 0.0)
                ages.append(info["age"])
    return {"k": k, "n_letter_cells": len(deltas),
            "min_delta_pp": round(100*min(deltas),4), "mean_delta_pp": round(100*statistics.mean(deltas),4),
            "min_snap_only_delta_pp": round(100*min(snap_deltas),4),
            "mean_snap_only_delta_pp": round(100*statistics.mean(snap_deltas),4),
            "f2_margin_min": min(margins), "f2_margin_mean": round(statistics.mean(margins),4),
            "max_age_in_letter": max(ages),
            "verdict": "PASS" if min(deltas) >= 0 else "FAIL",
            "snap_only_verdict": "PASS" if min(snap_deltas) >= 0 else "FAIL"}

letter10 = letter_for(10)
# sweep K to find certifiable range
k_sweep = []
for k in [4,8,10,14,20,26,30,40,50,60,80,100,150,200,300,400]:
    k_sweep.append(letter_for(k))
certified = [r["k"] for r in k_sweep if r["verdict"] == "PASS"]

# miss curve from REAL ages (survival of a K-recency window)
def miss_curve(K):
    miss = sum(1 for a in REAL_AGES if a >= K)/len(REAL_AGES)
    return {"K": K, "miss_rate": round(miss,4), "survival": round(1-miss,4)}
miss_points = [miss_curve(k) for k in [1,2,5,10,14,20,26,30,40,50,60,80,100,150,200,300,400]]

# kept-union-snap effect measured on the real session stream itself (fraction of
# re-read demands whose literal is in the compression-kept (oldest) set)
# proxy: item age in message-ids vs the oldest 1/ratio of the stream at each boundary
kept_effect = {}
for r in LETTER_R:
    thr = int(N*(1-1.0/r))
    in_kept = sum(1 for a in age_named["ages_ids"] if a >= thr)
    kept_effect[str(r)] = {"oldest_kept_threshold_ids": thr,
                            "revisits_that_old_or_older": in_kept,
                            "n_revisits": len(age_named["ages_ids"])}

# ---------- assemble report ----------
report = {
  "session": {k: sess[k] for k in ["id","source","model","started_at","ended_at","end_reason",
      "message_count","tool_call_count","api_call_count","input_tokens","output_tokens",
      "cache_read_tokens","cache_write_tokens","reasoning_tokens","title","parent_session_id",
      "compression_failure_error","compression_ineffective_count","compression_fallback_streak",
      "compression_overload_streak"]},
  "duration_seconds": round(dur_s,2), "duration_hours": round(dur_s/3600,3),
  "msg_span_seconds": round(dur_msg_s,2),
  "n_message_rows": N, "roles": dict(roles),
  "active_by_role": dict(active_flags), "compacted_by_role": dict(compacted_flags),
  "token_count_sum_in_messages": tokens_in_messages,
  "total_tokens_counted": (sess["input_tokens"]+sess["output_tokens"]+sess["cache_read_tokens"]+sess["reasoning_tokens"]),
  "tool_calls_parsed_by_name": dict(call_names.most_common()),
  "tool_result_rows_by_name": dict(tool_result_names.most_common()),
  "named_retrieval_counts": {n: call_names.get(n,0) for n in sorted(NAMED)},
  "named_result_rows": {n: tool_result_names.get(n,0) for n in sorted(NAMED)},
  "age_named": {"n_demands": age_named["n_demands"], "n_revisit": age_named["n_revisit"],
                "stats_cycles": age_named_st,
                "stats_ids": stats(age_named["ages_ids"]),
                "stats_seconds": {k:v for k,v in stats(age_named["ages_seconds"]).items()}},
  "age_all_retrieval": {"n_demands": age_all["n_demands"], "n_revisit": age_all["n_revisit"],
                "stats_cycles": age_all_st},
  "shape_named": shape_named, "shape_all": shape_all,
  "compaction_handoffs": handoffs,
  "windows": windows,
  "distinct_items_per_window": [w["distinct_items"] for w in windows],
  "real_ages_n": len(REAL_AGES), "real_ages_sample": REAL_AGES[:20],
  "real_ages_max": max(REAL_AGES),
  "letter_K10_corrected": letter10,
  "k_sweep": k_sweep, "certified_K_from_sweep": certified,
  "miss_curve_from_real_ages": miss_points,
  "kept_union_snap_real_stream_effect": kept_effect,
}
with open(os.path.join(OUT,"mining-report.json"),"w") as f:
    json.dump(report,f,indent=2,default=str)

# ---------- print compact console report ----------
def j(x): return json.dumps(x, indent=2, default=str)
print("=== SESSION ==="); print(j(report["session"]))
print("duration_hours", report["duration_hours"], "| msg_span_seconds", report["msg_span_seconds"])
print("=== MESSAGE ROWS ==="); print("n_message_rows", N, "roles", dict(roles), "compacted_by_role", dict(compacted_flags), "active_by_role", dict(active_flags))
print("token_count_sum_in_messages", tokens_in_messages, "total_tokens_counted", report["total_tokens_counted"])
print("=== TOOL CALLS (parsed from tool_calls JSON) ==="); print(j(report["tool_calls_parsed_by_name"]))
print("=== TOOL RESULT ROWS (tool_name) ==="); print(j(report["tool_result_rows_by_name"]))
print("=== AGE (named read/session_search/memory), cycles=demands since last served ==="); print(j(age_named_st))
print("age ids stats", j(stats(age_named["ages_ids"])))
print("age seconds stats", j(stats(age_named["ages_seconds"])))
print("=== AGE (all retrieval), cycles ==="); print(j(age_all_st))
print("=== DEMAND SHAPE named ==="); print(j(shape_named))
print("=== DEMAND SHAPE all ==="); print(j(shape_all))
print("=== COMPACTION HANDOFFS ==="); print(j(handoffs))
print("=== WINDOWS ==="); print(j(windows))
print("=== DISTINCT ITEMS PER WINDOW ===", report["distinct_items_per_window"])
print("=== REAL AGES n/max/sample ===", len(REAL_AGES), max(REAL_AGES), REAL_AGES[:20])
print("=== LETTER K=10 CORRECTED (kept U snap, real ages) ==="); print(j(letter10))
print("=== K SWEEP ===");
for r in k_sweep: print(" K=%-4d min_delta_pp=%-9s verdict=%-4s snap_only_min=%-9s max_age_in_letter=%s f2_margin_mean=%s" % (
    r["k"], r["min_delta_pp"], r["verdict"], r["min_snap_only_delta_pp"], r["max_age_in_letter"], r["f2_margin_mean"]))
print("certified_K_from_sweep", certified)
print("=== MISS CURVE (real ages) ==="); print(j(miss_points))
print("=== KEPT-UNION-SNAP real-stream effect ==="); print(j(kept_effect))
print("REPORT_JSON: "+os.path.join(OUT,"mining-report.json"))
