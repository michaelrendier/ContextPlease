"""2026-12-04.  The Lin distributional thesaurus (installed with NLTK): is 'powder' a neighbour of 'dust', and 'cheese' of 'powder'?  Read only."""
from nltk.corpus import lin_thesaurus as lin
def N(w):
    best = {}
    for fid, syns in lin.scored_synonyms(w):
        if "N" in fid:
            best = dict(syns)
    return sorted(best.items(), key=lambda x: -x[1])
for w in ("dust", "powder", "cheese", "ketchup"):
    n = N(w); print(f"{w:8} {len(n)} neighbours; first 20: " + ", ".join(f"{a} {s:.3f}" for a, s in n[:20]))
for a, b in (("dust", "powder"), ("powder", "dust"), ("powder", "cheese"), ("cheese", "powder"), ("dust", "cheese"), ("dust", "ketchup"), ("powder", "ketchup")):
    n = N(a); names = [x for x, _ in n]
    print(f"  {a:7} -> {b:8} " + (f"rank {names.index(b)+1} of {len(n)}, score {dict(n)[b]:.3f}" if b in names else "not listed"))
