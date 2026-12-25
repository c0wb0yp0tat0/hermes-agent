"""Runner: reproduces the published gate receipt (sweep_age_fixed.csv, f4b47c10...).
Imports probe.run_sweep() and writes results/sweep.csv with the identical writer
probe.py's __main__ uses. Deterministic: fixed seeds, fixed parameters.
"""
import csv, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import probe

os.makedirs("results", exist_ok=True)
res = probe.run_sweep()
with open("results/sweep.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(res[0].keys()))
    w.writeheader()
    w.writerows(res)
print("done", len(res))
