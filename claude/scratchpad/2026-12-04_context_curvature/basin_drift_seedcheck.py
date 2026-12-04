"""ADDED AFTER SEEING THE RESULTS (2026-12-04): does the seed matter?  Same rule, same contexts, other seeds; and how much of each context's own neighbourhood the basin already holds."""
import numpy as np
exec(open(__file__.replace("basin_drift_seedcheck.py", "basin_drift.py")).read().split("def food(w)")[0])
def food(w): return any(s.lexname() == "noun.food" for s in wn.synsets(w.replace(" ", "_"), "n"))
def basin_of(seed):
    r1 = set(N(seed)) - {seed}; return r1 | ({m for w in r1 for m in N(w)} - {seed})
for seed in ("dust", "idea", "government", "dog", "powder"):
    b = basin_of(seed); row = []
    for group in (KITCHEN, ROAD):
        cover, fs, n = [], [], []
        for c in group:
            near = set().union(*(set(N(x)) for x in c)) - set(c); kept = near & b
            cover.append(len(kept) / len(near)); n.append(len(kept)); fs.append(np.mean([food(w) for w in kept]) if kept else np.nan)
        row.append(f"{'kitchen' if group is KITCHEN else 'road':7}: basin holds {np.mean(cover):5.1%} of the context's neighbours, kept ~{int(np.mean(n)):3}, food {np.nanmin(fs):5.1%}..{np.nanmax(fs):5.1%}")
    print(f"seed {seed:11} basin {len(b):5} | " + " | ".join(row))
