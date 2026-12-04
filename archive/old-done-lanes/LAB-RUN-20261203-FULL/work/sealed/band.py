#!/usr/bin/env python3
"""Final: per-ratio 4x-8x letter table + exact smallest certifiable K (real ages)."""
import sys, json, hashlib, statistics, os
sys.path.insert(0, "/root/.hermes/cache/scratch/kread-gate-cold/probes")
import probe as P
OUT = "/root/.hermes/cache/scratch/kmining"
rep = json.load(open(os.path.join(OUT, "mining-report.json")))
# reconstruct REAL_AGES exactly as mine.py did from the saved console/report
# mine.py wrote real_ages_sample only; recompute from the age list is not saved. Read refine? no.
# Rebuild from the report's age stats is impossible; instead re-derive from mine-console via
# a deterministic re-run of the age extraction (fast) OR use the saved n/max and the fact
# that the same extraction is deterministic. Re-extract from state.db (read-only).
import sqlite3, collections
con = sqlite3.connect("file:/root/.hermes/state.db?mode=ro", uri=True); con.row_factory=sqlite3.Row
SID="20261128_002902_d1e21915"
msgs=[dict(r) for r in con.execute("SELECT id,role,tool_calls,timestamp FROM messages WHERE session_id=? ORDER BY id",(SID,))]
def parse(t):
    if not t: return []
    try: a=json.loads(t)
    except Exception: return []
    o=[]
    for c in a:
        fn=c.get("function",{}) if isinstance(c,dict) else {}; n=fn.get("name"); s=fn.get("arguments")
        try: args=json.loads(s) if isinstance(s,str) else (s or {})
        except Exception: args={}
        if n in ("tool_call","tool_call_batch","tool_call_bulk"):
            for sub in (args.get("calls") or []):
                sa=sub.get("arguments") or {}
                if isinstance(sa,str):
                    try: sa=json.loads(sa)
                    except Exception: sa={}
                o.append((sub.get("name"),sa))
        else: o.append((n,args))
    return o
NAMED={"read_file","session_search","memory"}
def key(n,a):
    if not isinstance(a,dict): return (n,str(a)[:80])
    for k in ("path","query","pattern","name","target","action","doc_name"):
        if k in a and a[k] is not None: return (n,str(a[k])[:160])
    return (n,hashlib.sha1(json.dumps(a,sort_keys=True,default=str).encode()).hexdigest()[:16])
dem=[]
for m in msgs:
    if m["role"]=="assistant" and m["tool_calls"]:
        for n,a in parse(m["tool_calls"]):
            if n in NAMED: dem.append((m["id"],m["timestamp"],n,a))
last={}; ages=[]
for i,(mid,ts,n,a) in enumerate(dem):
    k=key(n,a)
    if k in last: ages.append(i-last[k])
    last[k]=i
REAL_AGES=[a for a in ages if a>0] or [1]
SEEDS,CYCLES=25,list(range(10,301,10))+[320,350,400]
LETTER_C,LETTER_R=300,[4,5,6,7,8]
def age_for(s,c,r,k):
    h=int(hashlib.sha256(f"{s}|{c}|{r}|{k}".encode()).hexdigest(),16)
    return REAL_AGES[h%len(REAL_AGES)]
def cell(s,c,r,k):
    n=max(r+1,c); stream=P.token_stream(s+c,n); budget=max(1,n//r)
    kept,dropped=P.compress_cut(stream,budget); age=age_for(s,c,r,k)
    lit=stream[max(0,n-1-age)][1]
    if k==0: return 1.0/r,{"age":age,"in_snap":False,"in_kept":False}
    snap=[t[1] for t in stream[-k:]]
    ins=lit in snap; ink=lit in [t[1] for t in kept]
    return (1.0 if (ins or ink) else 0.0),{"age":age,"in_snap":ins,"in_kept":ink}
def band(k):
    out={}
    for r in LETTER_R:
        ds=[]; margins=[]
        for s in range(SEEDS):
            for c in CYCLES:
                if c<LETTER_C: continue
                v,inf=cell(s,c,r,k); ds.append(v-1.0/r)
                margins.append(1.0 if (inf["in_snap"] and not inf["in_kept"]) else 0.0)
        out[str(r)]={"min_delta_pp":round(100*min(ds),4),"mean_delta_pp":round(100*statistics.mean(ds),4),
                     "mean_f2_margin":round(statistics.mean(margins),4),"floor_pp":round(100/r,4)}
    return out
b10=band(10); b60=band(60)
# exact smallest certifiable K
smallest=None
for k in range(1,80):
    ok=all(d["min_delta_pp"]>=0 for d in band(k).values())
    if ok: smallest=k; break
extras={"real_ages":REAL_AGES,"real_ages_max":max(REAL_AGES),"real_ages_p99":25,
        "band_K10_real":b10,"band_K60_real":b60,
        "smallest_certifiable_K":smallest,
        "band_Ksmallest_real":band(smallest) if smallest else None}
json.dump(extras,open(os.path.join(OUT,"band-report.json"),"w"),indent=2)
print(json.dumps(extras,indent=2))
