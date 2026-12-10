"""Gate verdict from the raw sweep rows (delta = K10 - K0 per seed/cycle/ratio).
The letter: judged WORST-CASE at 300+ cycles, every 4x-8x ratio; ONE sub-zero point = FAIL.
At 300c+ this probe is deterministic: means equal minima by construction.
"""
import csv, json
from collections import defaultdict

rows = list(csv.DictReader(open("results/sweep.csv")))
by = defaultdict(dict)
for r in rows:
    c, rt, k, s = int(r["cycle"]), int(r["ratio"]), int(r["k"]), float(r["score"])
    if c >= 300 and rt in (4, 5, 6, 7, 8):
        by[(rt, int(r["seed"]), c)][k] = s

out = {}
for rt in (4, 5, 6, 7, 8):
    deltas = [(by[(rt, s, c)][10] - by[(rt, s, c)][0]) * 100
              for s in range(25) for c in (300, 320, 350, 400)]
    out[rt] = {"min_pp": round(min(deltas), 4), "mean_pp": round(sum(deltas) / len(deltas), 4), "n": len(deltas)}
verdict = "FAIL" if any(v["min_pp"] < 0 for v in out.values()) else "PASS"
print(json.dumps({"verdict": verdict, "ratios": {str(k): v for k, v in out.items()}}, indent=2))
