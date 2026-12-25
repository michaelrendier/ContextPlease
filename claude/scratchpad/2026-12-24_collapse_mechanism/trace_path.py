import sys, itertools, math
sys.path.insert(0, '/home/rendier/Projects/ThePlace')
from ValaQuenta.engines.sedenion_algebra.demarrais_boxkite import cdp, structure as S, links as L
tab = cdp.table(); ks = S.box_kites()
def dvec(L_, U_, sg): return cdp.vec((1, L_), (sg, U_))
def support(v): return sorted(i for i, x in enumerate(v) if abs(x) > 1e-12)
print('A. the quaternion H_s = span(e0, e8, e_s, e_(s+8)) and where the kite s products land')
for s in range(1, 8):
    Hs = {0, s, 8, s + 8}
    closed = all(tab[i, j][1] in Hs for i in Hs for j in Hs)                         # closed under the product?
    # the 16 ordered products of the two strut ends of every strut, support must lie in H_s
    sup = set(); K = ks[s]
    for t in K['struts']:
        a, b = t[0], t[1]; (La, Ua), (Lb, Ub) = K['vertices'][a], K['vertices'][b]
        for sa in (1, -1):
            for sb in (1, -1):
                sup |= set(support(cdp.mul(dvec(La, Ua, sa), dvec(Lb, Ub, sb)))); sup |= set(support(cdp.mul(dvec(Lb, Ub, sb), dvec(La, Ua, sa))))
    print(f'  s={s}: H_s = {sorted(Hs)} closed under the product: {closed};  supports of all strut-end products: {sorted(sup)}  inside H_s: {sup <= Hs}')
print()
print('B. what a station element e_s, e_(s+8) does to the kite s diagonals (left product), and the intersections of the seven quaternions')
inter = set(range(16))
for s in range(1, 8): inter &= {0, s, 8, s + 8}
print('  intersection of the seven H_s:', sorted(inter), ' pairwise intersections:', {tuple(sorted({0, a, 8, a + 8} & {0, b, 8, b + 8})) for a in range(1, 8) for b in range(1, 8) if a < b})
for s in (1, 2, 4):
    K = ks[s]; diags = [(L_, U_, sg) for (L_, U_) in K['vertices'].values() for sg in (1, -1)]; where = {}
    for kk, KK in ks.items():
        for let, (L_, U_) in KK['vertices'].items():
            for sg in (1, -1): where[(L_, U_, sg)] = (kk, let)
    stats = {}
    for gen in (s, s + 8):
        for side in ('left', 'right'):
            imgs = []
            for d in diags:
                dv = dvec(*d); r = cdp.mul(cdp.vec((1, gen)), dv) if side == 'left' else cdp.mul(dv, cdp.vec((1, gen))); sp = support(r)
                nrm = math.sqrt(sum(x * x for x in r))
                tag = 'other'
                if len(sp) == 2 and abs(abs(r[sp[0]]) - abs(r[sp[1]])) < 1e-12:
                    sg2 = 1 if r[sp[0]] * r[sp[1]] > 0 else -1; key = (min(sp), max(sp), sg2)
                    if sp[0] < 8 <= sp[1]: tag = where.get(key, 'a diagonal not in any kite')
                imgs.append(tag)
            stats[(gen, side)] = imgs
    print(f'  kite {s}: images of its 12 diagonals ->', {f'e{g} {sd}': sorted({str(x) for x in v})[:6] for (g, sd), v in stats.items()})
