"""Scratch check, not the engine: de Marrais kites from Cayley-Dickson doubling only (no ValaQuenta imports)."""
from itertools import combinations, product
def conj(a): return [a[0]] + [-x for x in a[1:]]
def mul(a, b):                       # (p,q)(r,s) = (pr - s* q, s p + q r*)
    n = len(a)
    if n == 1: return [a[0]*b[0]]
    h = n//2; p,q,r,s = a[:h],a[h:],b[:h],b[h:]
    return ([x-y for x,y in zip(mul(p,r), mul(conj(s),q))] + [x+y for x,y in zip(mul(s,p), mul(q,conj(r)))])
def dy(i, j, sg): v=[0]*16; v[i]=1; v[j]=sg; return v
def zero(x, y): return not any(mul(x, y))
planes = list(combinations(range(1,16), 2))
dmz = {}
for P, Q in combinations(planes, 2):
    hit = [(a,b) for a,b in product((1,-1), repeat=2) if zero(dy(*P,a), dy(*Q,b))]
    if hit: dmz[P,Q] = hit
assessors = sorted({p for pq in dmz for p in pq})
print("planes searched", len(planes), "| assessors", len(assessors), "| edges", len(dmz), "| zero-dividing diagonal pairs", sum(map(len, dmz.values())))
# kites = connected components of the edge graph
comp, seen = [], set()
for a in assessors:
    if a in seen: continue
    stack, c = [a], []
    seen.add(a)
    while stack:
        x = stack.pop(); c.append(x)
        for P, Q in dmz:
            y = Q if P == x else P if Q == x else None
            if y and y not in seen: seen.add(y); stack.append(y)
    comp.append(sorted(c))
print("kites", len(comp), "sizes", [len(c) for c in comp])
for k in comp:
    s = {L ^ U for L, U in k}
    E = {pq: v for pq, v in dmz.items() if pq[0] in k}
    struts = [(P, Q) for P, Q in combinations(k, 2) if (P, Q) not in E]
    sign = {pq: ('-' if all(a != b for a, b in v) else '+' if all(a == b for a, b in v) else '?') for pq, v in E.items()}
    tri = [t for t in combinations(k, 3) if all(p in E for p in combinations(t, 2))]
    kinds = [''.join(sorted(sign[p] for p in combinations(t, 2))) for t in tri]
    print(f"XOR {s} s={min(s)-8}: struts {len(struts)} strut-L-xor {sorted({P[0]^Q[0] for P,Q in struts})} edges {len(E)} triangles {len(tri)}",
          {x: kinds.count(x) for x in sorted(set(kinds))})
    if min(s) == 9:
        print("   kite I assessors", k); print("   struts", struts)
        for t, x in zip(tri, kinds): print("   ", x, [p for p in t])
