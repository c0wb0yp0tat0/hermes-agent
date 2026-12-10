#!/usr/bin/env python3
"""Refinements: robust rho (D2), re-read inflation across compactions, memory-op
denominator via record_builtin_memory_call semantics, ranking evidence."""
import sqlite3, json, re, math, statistics, collections, os, hashlib
OUT = "/root/.hermes/cache/scratch/kmining"
con = sqlite3.connect("file:/root/.hermes/state.db?mode=ro", uri=True)
con.row_factory = sqlite3.Row
SID = "20261128_002902_d1e21915"
report = json.load(open(os.path.join(OUT, "mining-report.json")))

msgs = [dict(r) for r in con.execute(
    "SELECT id, role, content, tool_calls, tool_name, timestamp FROM messages "
    "WHERE session_id=? ORDER BY id", (SID,))]
N = len(msgs)

def parse_calls(tc_json):
    if not tc_json: return []
    try: arr = json.loads(tc_json)
    except Exception: return []
    out = []
    for c in arr:
        fn = c.get("function", {}) if isinstance(c, dict) else {}
        name = fn.get("name"); a = fn.get("arguments")
        try: args = json.loads(a) if isinstance(a, str) else (a or {})
        except Exception: args = {}
        if name in ("tool_call","tool_call_batch","tool_call_bulk"):
            for sub in (args.get("calls") or []):
                sa = sub.get("arguments") or {}
                if isinstance(sa,str):
                    try: sa=json.loads(sa)
                    except Exception: sa={}
                out.append((sub.get("name"), sa))
        else:
            out.append((name, args))
    return out

RETRIEVAL = {"read_file","session_search","memory","search_files","skill_view","skill_manage"}
NAMED = {"read_file","session_search","memory"}
def item_key(name,args):
    if not isinstance(args,dict): return (name,str(args)[:80])
    for k in ("path","query","pattern","name","target","action","doc_name"):
        if k in args and args[k] is not None: return (name,str(args[k])[:160])
    return (name,hashlib.sha1(json.dumps(args,sort_keys=True,default=str).encode()).hexdigest()[:16])

calls = []
for i,m in enumerate(msgs):
    if m["role"]=="assistant" and m["tool_calls"]:
        for n,a in parse_calls(m["tool_calls"]):
            if n: calls.append((m["id"],m["timestamp"],i,n,a))
demands = [c for c in calls if c[3] in RETRIEVAL]
named = [c for c in calls if c[3] in NAMED]

# ---- robust rho (D2): burst = windows with count >= 2x mean; quiet = count 1..below ----
def rho(demand_list, width=40, label=""):
    ids=[c[0] for c in demand_list]; lo,hi=min(ids),max(ids)
    nb=max(1,int((hi-lo)/width)+1); counts=[0]*nb
    for x in ids: counts[min(nb-1,int((x-lo)/width))]+=1
    mean=statistics.mean(counts)
    # definition A: burst=count>=2*mean, quiet=0<count<2*mean
    burst=[c for c in counts if c>=2*mean] if mean>0 else []
    quiet=[c for c in counts if 0<c<2*mean] if mean>0 else []
    rhoA=(statistics.mean(burst)/statistics.mean(quiet)) if burst and quiet else None
    # definition B: top quartile of nonzero windows vs the rest (all windows)
    nz=sorted(counts,reverse=True); k=max(1,len(nz)//4)
    top=nz[:k]; rest=nz[k:]
    rhoB=(statistics.mean(top)/statistics.mean(rest)) if rest and statistics.mean(rest)>0 else None
    # definition C: burst windows (count>=2) vs quiet nonzero windows (count==1)
    b2=[c for c in counts if c>=2]; q1=[c for c in counts if c==1]
    rhoC=(statistics.mean(b2)/statistics.mean(q1)) if b2 and q1 else None
    # Fano / CV on inter-arrival gaps (in message ids)
    gaps=[ids[i+1]-ids[i] for i in range(len(ids)-1)]
    return {"label":label,"n_demands":len(ids),"n_windows":nb,"mean_per_window":round(mean,4),
            "max_per_window":max(counts),"n_nonzero_windows":sum(1 for c in counts if c>0),
            "rho_A_burst_vs_quiet":round(rhoA,3) if rhoA else None,
            "rho_B_topquartile_vs_rest":round(rhoB,3) if rhoB else None,
            "rho_C_count>=2_vs_count==1":round(rhoC,3) if rhoC else None,
            "gaps_fano":round(statistics.pvariance(gaps)/statistics.mean(gaps),3),
            "gaps_cv":round(statistics.pstdev(gaps)/statistics.mean(gaps),3),
            "gaps_median":statistics.median(gaps),"gaps_mean":round(statistics.mean(gaps),3),
            "gaps_max":max(gaps)}
rho_named = rho(named,40,"named read/session_search/memory")
rho_all = rho(demands,40,"all retrieval")

# ---- re-read inflation across compaction boundaries ----
handoffs = report["compaction_handoffs"]
bounds = [r["id"] for r in handoffs]
bmap = [0]+bounds+[msgs[-1]["id"]+1]
seen_before = set()
win_stats=[]
for w in range(len(bmap)-1):
    lo,hi=bmap[w],bmap[w+1]
    wd=[c for c in demands if lo<=c[0]<hi]
    keys=[item_key(c[3],c[4]) for c in wd]
    cross = sum(1 for k in keys if k in seen_before)  # re-read of an item from an EARLIER window
    within = sum(1 for i,k in enumerate(keys) if k in set(keys[:i]))
    nmsg = sum(1 for m in msgs if lo<=m["id"]<hi)
    win_stats.append({"window":w,"n_messages":nmsg,"n_retrieval":len(wd),
                      "retrieval_per_100_messages":round(100*len(wd)/nmsg,3) if nmsg else None,
                      "reread_cross_compaction":cross,"reread_within_window":within,
                      "distinct_items":len(set(keys))})
    seen_before.update(keys)

# before/after each boundary: retrieval density in +/- 200 message-id span
boundary_effect=[]
for b in bounds:
    before=[c for c in demands if b-200<=c[0]<b]
    after=[c for c in demands if b<=c[0]<b+200]
    nb=sum(1 for m in msgs if b-200<=m["id"]<b); na=sum(1 for m in msgs if b<=m["id"]<b+200)
    bkeys={item_key(c[3],c[4]) for c in before}
    reafter=sum(1 for c in after if item_key(c[3],c[4]) in bkeys)
    boundary_effect.append({"boundary_id":b,"before_calls":len(before),"after_calls":len(after),
       "before_msgs":nb,"after_msgs":na,
       "before_density_per100":round(100*len(before)/nb,3) if nb else None,
       "after_density_per100":round(100*len(after)/na,3) if na else None,
       "after_rereads_from_before":reafter})

# ---- record_builtin_memory_call denominator: memory tool calls + their operations ----
mem_calls=[c for c in calls if c[3]=="memory"]
mem_ops=[]
for c in mem_calls:
    a=c[4] if isinstance(c[4],dict) else {}
    ops=a.get("operations")
    action=a.get("action")
    if isinstance(ops,list) and ops:
        mem_ops.append({"id":c[0],"n_ops":len(ops),"actions":[o.get("action") if isinstance(o,dict) else None for o in ops]})
    else:
        mem_ops.append({"id":c[0],"n_ops":1,"actions":[action]})
op_counts=collections.Counter(a for m in mem_ops for a in m["actions"] if a)
total_ops=sum(m["n_ops"] for m in mem_ops)

# ---- ranking evidence for alternate sessions ----
alts=["20261020_153038_5b8a5f48","20261130_100532_bac197d6","20261025_000143_0921db62","20261111_071203_9355b452"]
alt_evidence=[]
for a in alts:
    s=dict(con.execute("SELECT id,message_count,tool_call_count,api_call_count,input_tokens,cache_read_tokens,compression_failure_error FROM sessions WHERE id=?",(a,)).fetchone())
    n=con.execute("SELECT count(*) FROM messages WHERE session_id=?",(a,)).fetchone()[0]
    comp=con.execute("SELECT count(*),sum(length(content)) FROM messages WHERE session_id=? AND content LIKE '%CONTEXT COMPACTION%'",(a,)).fetchone()
    rr=con.execute("SELECT sum(tool_name='read_file'),sum(tool_name='session_search'),sum(tool_name='memory') FROM messages WHERE session_id=?",(a,)).fetchone()
    loss=con.execute("SELECT count(*) FROM messages WHERE session_id=? AND (content LIKE '%SKILL_PRUNED%lost its content%' OR content LIKE '%Matrix data gone%' OR content LIKE '%not yet located in session_search%' OR content LIKE '%ladder JSONs%')",(a,)).fetchone()[0]
    alt_evidence.append({"id":a,"message_rows":n,"message_count":s["message_count"],
       "tool_call_count":s["tool_call_count"],"api_call_count":s["api_call_count"],
       "input_tokens":s["input_tokens"],"cache_read_tokens":s["cache_read_tokens"],
       "compression_failure_error":s["compression_failure_error"],
       "compaction_handoff_rows":comp[0],"compaction_handoff_bytes":comp[1],
       "read_file":rr[0],"session_search":rr[1],"memory":rr[2],
       "context_loss_marker_rows":loss})

extra={"rho_named":rho_named,"rho_all":rho_all,"window_reread_stats":win_stats,
       "boundary_effect":boundary_effect,
       "memory_op_denominator":{"n_memory_tool_calls":len(mem_calls),
           "total_ops_record_builtin_memory_call":total_ops,
           "op_action_counts":dict(op_counts),"per_call":mem_ops},
       "alt_session_evidence":alt_evidence}
json.dump(extra,open(os.path.join(OUT,"refine-report.json"),"w"),indent=2,default=str)
print(json.dumps(extra,indent=2,default=str))
