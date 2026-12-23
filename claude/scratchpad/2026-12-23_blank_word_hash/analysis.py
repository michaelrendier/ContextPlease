"""Analysis of hashed.tsv.gz (see PREREG.md): E1 collisions, E2 exact decode, E3 nearness with a shuffled-class control. Writes results.json. Run with the ValaQuenta venv."""
import collections, gzip, json, math, os, random
from gmpy2 import mpz

HERE = os.path.dirname(os.path.abspath(__file__))
LP = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71]
CP = [73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167]
REL = ['hypernyms', 'instance_hypernyms', 'hyponyms', 'instance_hyponyms', 'member_holonyms', 'substance_holonyms', 'part_holonyms', 'member_meronyms', 'substance_meronyms', 'part_meronyms', 'attributes', 'entailments', 'causes', 'also_sees', 'verb_groups', 'similar_tos', 'topic_domains', 'region_domains', 'usage_domains']
norm = lambda w: ''.join(c for c in w.lower() if c.isalpha() and c.isascii())
def spell(word):
    code = mpz(1)
    for i, ch in enumerate(norm(word)): code *= mpz(LP[i % 20]) ** (ord(ch) - 96)
    return code
rows = []
with gzip.open(os.path.join(HERE, 'hashed.tsv.gz'), 'rt') as f:
    for line in f:
        lem, syn, pos, vec, addr, delta = line.rstrip('\n').split('\t'); rows.append((lem, syn, pos, vec, mpz(addr), int(delta)))
N = len(rows); R = {'rows': N}
# ---- classes
csize = collections.Counter(r[3] for r in rows)
order = [v for v, _ in csize.most_common()]; cid = {v: i + 1 for i, v in enumerate(order)}
R['classes'] = [{'id': cid[v], 'size': csize[v], 'vec': v, 'name': ', '.join(f'{REL[i]}={e}' for i, e in enumerate(int(x) for x in v.split(',')) if e) or '(no relation among the 19)'} for v in order]
# ---- E1 collisions
by = collections.defaultdict(list)
for i, r in enumerate(rows): by[r[4]].append(i)
groups = {a: ix for a, ix in by.items() if len(ix) > 1}
cat = collections.Counter(); crow = collections.Counter(); ex = []
for a, ix in groups.items():
    lems = {rows[i][0] for i in ix}; nl = {norm(l) for l in lems}
    k = 'same lemma, same class (different senses)' if len(lems) == 1 else ('different spellings of the same letters (case, underscore, hyphen, apostrophe)' if len(nl) == 1 else 'OTHER')
    cat[k] += 1; crow[k] += len(ix)
R['E1'] = {'distinct_addresses': len(by), 'rows': N, 'rows_in_collision': sum(len(v) for v in groups.values()), 'collision_groups': len(groups), 'by_category_groups': dict(cat), 'by_category_rows': dict(crow),
           'largest_groups': sorted(([len(ix), rows[ix[0]][0], cid[rows[ix[0]][3]]] for ix in groups.values()), reverse=True)[:25]}
R['collision_groups'] = [[str(a), [[rows[i][0], rows[i][1], rows[i][2]] for i in ix], cid[rows[ix[0]][3]]] for a, ix in sorted(groups.items(), key=lambda kv: (rows[kv[1][0]][0].lower(), kv[1][0]))]
# ---- E2 exact decode from (addr, delta) alone
bad_ctx = bad_sp = 0; wrap_bad = other_bad = 0; lost = 0; dropped_examples = []; other_examples = []
for lem, syn, pos, vec, addr, delta in rows:
    full = addr - delta; exps = []
    for p in CP:
        e = 0
        while full % p == 0: full //= p; e += 1
        exps.append(e)
    if ','.join(map(str, exps)) != vec: bad_ctx += 1
    ex_by = []
    for p in LP:
        e = 0
        while full % p == 0: full //= p; e += 1
        ex_by.append(e)
    leftover = full != 1
    dec = ''.join(chr(96 + e) for e in ex_by if 0 < e <= 26)
    n = norm(lem)
    if lem.lower() != n: lost += 1
    if dec != n or leftover:
        if len(n) > 20: wrap_bad += 1
        else:
            other_bad += 1
            if len(other_examples) < 20: other_examples.append([lem, syn, dec, n])
R['E2'] = {'context_exponents_not_recovered': bad_ctx, 'spelling_not_recovered_over_20_letters': wrap_bad, 'spelling_not_recovered_other': other_bad, 'other_examples': other_examples,
           'rows_whose_lemma_loses_characters_in_the_hash': lost, 'delta_max': max(r[5] for r in rows), 'delta_median': sorted(r[5] for r in rows)[N // 2],
           'lemmas_over_20_letters_rows': sum(1 for r in rows if len(norm(r[0])) > 20)}
# ---- E3 nearness (on the full code = addr - delta, equal to the address up to delta)
def adjacent(fulls_rows):
    by_code = collections.defaultdict(list)
    for code, i in fulls_rows: by_code[code].append(i)
    codes = sorted(by_code)
    gaps = []
    for a, b in zip(codes, codes[1:]): gaps.append((float(((b - a) * mpz(10) ** 40) // a) / 1e40, a, b))
    return by_code, gaps
def pair_stats(by_code, gaps, K, cls_of, pos_of, lem_of):
    best = sorted(gaps, key=lambda g: g[0])[:K]; sc = sp = sf = 0
    for g, a, b in best:
        ia, ib = by_code[a][0], by_code[b][0]
        sc += cls_of(ia) == cls_of(ib); sp += bool({pos_of(i) for i in by_code[a]} & {pos_of(i) for i in by_code[b]}); sf += lem_of(ia)[:1].lower() == lem_of(ib)[:1].lower()
    return {'K': K, 'same_class': sc / K, 'same_pos': sp / K, 'same_first_letter': sf / K}
by_code, gaps = adjacent([(r[4] - r[5], i) for i, r in enumerate(rows)])
gs = sorted(g for g, _, _ in gaps)
R['E3'] = {'distinct_full_codes': len(by_code), 'ln_min': math.log(int(min(by_code))), 'ln_max': math.log(int(max(by_code))), 'gap_min': gs[0], 'gap_p01': gs[len(gs) // 100], 'gap_median': gs[len(gs) // 2], 'gap_p99': gs[-len(gs) // 100],
           'below': {str(t): sum(1 for g in gs if g < t) for t in (1e-3, 1e-6, 1e-9, 1e-12, 1e-15, 1e-20)}}
K = 2000
cls_of = lambda i: rows[i][3]; pos_of = lambda i: rows[i][2]; lem_of = lambda i: rows[i][0]
R['E3']['real_nearest'] = pair_stats(by_code, gaps, K, cls_of, pos_of, lem_of)
allsame = sum(cls_of(by_code[a][0]) == cls_of(by_code[b][0]) for _, a, b in gaps) / len(gaps)
R['E3']['real_all_adjacent_same_class'] = allsame
closest = sorted(gaps, key=lambda g: g[0])[:300]
R['closest_pairs'] = [[g, [[rows[i][0], rows[i][1], cid[rows[i][3]]] for i in by_code[a][:3]], [[rows[i][0], rows[i][1], cid[rows[i][3]]] for i in by_code[b][:3]]] for g, a, b in closest]
# control: permute the classes among rows, keep the spelling
rng = random.Random(20261223); vecs = [r[3] for r in rows]; perm = vecs[:]; rng.shuffle(perm)
cmap = {}
def ctx(v):
    if v not in cmap:
        c = mpz(1)
        for p, e in zip(CP, (int(x) for x in v.split(','))): c *= mpz(p) ** e
        cmap[v] = c
    return cmap[v]
spells = {}
def sp(l):
    if l not in spells: spells[l] = spell(l)
    return spells[l]
cb, cg = adjacent([(sp(rows[i][0]) * ctx(perm[i]), i) for i in range(N)])
cgs = sorted(g for g, _, _ in cg)
R['E3']['control'] = {'distinct_full_codes': len(cb), 'gap_min': cgs[0], 'gap_median': cgs[len(cgs) // 2], 'below': {str(t): sum(1 for g in cgs if g < t) for t in (1e-3, 1e-6, 1e-9, 1e-12, 1e-15, 1e-20)},
                      'nearest': pair_stats(cb, cg, K, lambda i: perm[i], pos_of, lem_of),
                      'all_adjacent_same_class': sum(perm[cb[a][0]] == perm[cb[b][0]] for _, a, b in cg) / len(cg)}
json.dump(R, open(os.path.join(HERE, 'results.json'), 'w'))
print(json.dumps({k: R[k] for k in ('rows', 'E1', 'E2', 'E3')}, indent=1, default=str)[:6000])
