"""2026-12-04.  Cody: "dust on the road is called dirt or sand."  Which of dust's OWN neighbours does a context pick?  'dirt' and 'sand' are Cody's stated answer (INPUT): a check.
Candidates: ring 1 of 'dust' (Lin).  Order: (number of context words that list the candidate, summed Lin score).  Same contexts as basin_drift.py plus 'road' alone.  No weights."""
exec(open(__file__.replace("rename.py", "basin_drift.py")).read().split("def food(w)")[0])
C = sorted(N("dust"), key=lambda w: -N("dust")[w])
print("no context (dust's own order): " + ", ".join(C[:8]) + f"   | dirt rank {C.index('dirt')+1}, sand rank {C.index('sand')+1}, powder rank {C.index('powder')+1}")
for label, c in [("road", ("road",))] + [("road", x) for x in ROAD] + [("kitchen", x) for x in KITCHEN]:
    key = {w: (sum(w in N(x) for x in c), sum(N(x).get(w, 0) for x in c)) for w in C}
    r = sorted([w for w in C if key[w][0]], key=lambda w: (-key[w][0], -key[w][1], w))
    at = lambda w: r.index(w) + 1 if w in r else "-"
    print(f"{label:7} {' '.join(c):24} picks {len(r):3}: {', '.join(r[:7]):62} dirt {at('dirt')}  sand {at('sand')}  powder {at('powder')}")
