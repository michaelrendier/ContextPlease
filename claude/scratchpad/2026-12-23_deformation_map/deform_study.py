"""Deformation study (see PREREG addendum). Run with the ValaQuenta venv."""
import collections, gzip, json, math, os, random, sys
import numpy as np
sys.path.insert(0, '/home/rendier/Projects/ThePlace')
from ValaQuenta.engines.sedenion_algebra.scalar_boxkite import maths as M
import nltk
nltk.data.path.insert(0, '/home/rendier/Projects/ThePlace/NonRepository/nltk_data')
HERE = os.path.dirname(os.path.abspath(__file__)); LN = np.array(M._LN); LA = M.LOG_ANCHOR; REL = M.RELATION_METHODS
MAP0 = [0, 0, 4, 4, 1, 1, 1, 5, 5, 5, 6, 2, 2, 6, 2, 6, 3, 3, 3]
rng = random.Random(20261223)
R = {}
# ---- the documented sense hashings' context vectors (one per synset)
vec = {}
with gzip.open('/home/rendier/Projects/ThePlace/VAPMIP/FourthAgePaper/ScalarContextPropagation/map/scalar_context_map.tsv.gz', 'rt') as f:
    next(f)
    for line in f:
        t = line.rstrip('\n').split('\t'); vec[t[2]] = tuple(int(x) for x in t[8].split(','))
L_of = lambda e: float(np.dot(e, LN)); w_of = lambda L: math.tanh(0.5 * math.log(L / LA)) if L > 0 else None
def step_pred(w, delta):                          # closed form: windspeed after the log-code moves by delta
    L = LA * math.exp(2 * math.atanh(w)); return w_of(L + delta)
# ---- D2 on class-graph edges, and the per-relation range of deformations between neighbouring classes
classes = sorted(set(vec.values())); cset = set(classes); err = 0.0; nedge = 0; edge_rel = collections.defaultdict(list)
for e in classes:
    if L_of(e) <= 0: continue
    for i in range(19):
        q = list(e); q[i] += 1; q = tuple(q)
        if q in cset:
            w0 = w_of(L_of(e)); w1 = w_of(L_of(q)); pr = step_pred(w0, LN[i]); err = max(err, abs(pr - w1)); nedge += 1; edge_rel[i].append((w0, w1))
R['D2'] = {'class_edges_up': nedge, 'max_abs_error_closed_form_vs_engine': err}
# ---- D3 scalar 0 and D4 response over all scalars
R['D3'] = [{'relation': REL[i], 'delta': float(LN[i]), 'w_up': float(LN[i] / (2 * LA + LN[i])), 'w_down': float(-LN[i] / (2 * LA - LN[i]))} for i in range(19)]
grid = np.linspace(-0.995, 0.995, 399); resp = {}
for i in range(19):
    resp[REL[i]] = [[float(w), step_pred(float(w), LN[i]) - float(w)] for w in grid]
json.dump(resp, open(HERE + '/response_curves.json', 'w'))
real_w = sorted(w_of(L_of(e)) for e in classes if L_of(e) > 0); R['real_w_range'] = [real_w[0], real_w[-1]]
qs = [real_w[int(len(real_w) * q)] for q in (0.02, 0.25, 0.5, 0.75, 0.98)]
R['D4'] = {'bases': qs + [0.0, 0.5], 'table': {}, 'min_gap_between_relations': {}}
for b in R['D4']['bases']:
    d = sorted(step_pred(b, LN[i]) - b for i in range(19)); R['D4']['table'][str(round(b, 3))] = {'min_dw': d[0], 'max_dw': d[-1], 'min_gap_between_relations': min(y - x for x, y in zip(d, d[1:]))}
R['D4']['weight_spread'] = {'min': float(LN.min()), 'max': float(LN.max()), 'ratio': float(LN.max() / LN.min())}
# ---- D1/D5/D6 on text: SemCor (gold) and the tagged DSM-5
from nltk.corpus import semcor
from nltk.tree import Tree
def transitions(seqs):                              # seqs: list of lists of vec tuples; consecutive pairs inside a list
    out = []
    for s in seqs:
        for a, b in zip(s, s[1:]): out.append((a, b))
    return out
def summarise(trs, label):
    nz = collections.Counter(); rel = collections.defaultdict(list); dws = []; st = collections.Counter(); L1 = []
    for a, b in trs:
        d = np.array(b) - np.array(a); k = int(np.count_nonzero(d)); nz[min(k, 5)] += 1; L1.append(int(np.abs(d).sum()))
        for i in np.nonzero(d)[0]: rel[REL[i]].append(int(d[i]))
        stations = {MAP0[i] for i in np.nonzero(d)[0]}; st[len(stations)] += 1
        la, lb = L_of(a), L_of(b)
        if la > 0 and lb > 0: dws.append(abs(w_of(lb) - w_of(la)))
    n = len(trs)
    return {'label': label, 'transitions': n, 'relations_changed_share': {str(k): nz[k] / n for k in sorted(nz)}, 'stations_touched_share': {str(k): st[k] / n for k in sorted(st)},
            'median_abs_dw': float(np.median(dws)), 'mean_abs_dw': float(np.mean(dws)), 'median_L1': float(np.median(L1)),
            'range_per_relation': {r: {'min': min(v), 'max': max(v), 'count': len(v)} for r, v in rel.items()}}
def shuffled(seqs):
    out = []
    for s in seqs:
        t = s[:]; rng.shuffle(t); out.append(t)
    return out
# SemCor gold, per document: sequences are the sentences' tagged content words; control shuffles the senses within the document then re-cuts into the same sentence lengths
sem_seqs = []; sem_ctrl = []
for fid in semcor.fileids():
    doc = []
    for sent in semcor.tagged_sents(fid, tag='sem'):
        s = [vec[ch.label().synset().name()] for ch in sent if isinstance(ch, Tree) and hasattr(ch.label(), 'synset') and ch.label().synset().name() in vec]
        if len(s) > 1: doc.append(s)
    sem_seqs += doc
    flat = [x for s in doc for x in s]; rng.shuffle(flat); k = 0
    for s in doc: sem_ctrl.append(flat[k:k + len(s)]); k += len(s)
R['semcor_real'] = summarise(transitions(sem_seqs), 'SemCor gold, consecutive tagged words'); R['semcor_control'] = summarise(transitions(sem_ctrl), 'SemCor, senses shuffled within each document')
# DSM-5 tagged: unambiguous words and confident tags only
dsm = collections.defaultdict(list)
with gzip.open('/home/rendier/Projects/ThePlace/VAPMIP/Currentwork/SenseTagged/dsm5.sensetagged.tsv.gz', 'rt') as f:
    next(f)
    for line in f:
        t = line.rstrip('\n').split('\t')
        if len(t) > 8 and t[6] and t[6] in vec and (t[7] == 'mono' or float(t[8]) >= 0.30): dsm[int(t[0])].append(vec[t[6]])
dseqs = [s for s in dsm.values() if len(s) > 1]; allv = [x for s in dseqs for x in s]; rng.shuffle(allv); k = 0; dctrl = []
for s in dseqs: dctrl.append(allv[k:k + len(s)]); k += len(s)
R['dsm_real'] = summarise(transitions(dseqs), 'DSM-5 tagged (mono or confidence >= 0.30), consecutive'); R['dsm_control'] = summarise(transitions(dctrl), 'DSM-5, senses shuffled across the text')
# observed range of single steps between neighbouring classes, per relation
R['class_graph_range'] = {REL[i]: {'edges': len(edge_rel[i]), 'w_from_to_min_max': [min(a for a, _ in edge_rel[i]), max(b for _, b in edge_rel[i])] if edge_rel[i] else None, 'dw_min': min((b - a for a, b in edge_rel[i]), default=None), 'dw_max': max((b - a for a, b in edge_rel[i]), default=None)} for i in range(19)}
json.dump(R, open(HERE + '/deform_results.json', 'w'), indent=1); print(json.dumps({k: R[k] for k in ('D2', 'real_w_range', 'D4')}, indent=1)[:2500])
for k in ('semcor_real', 'semcor_control', 'dsm_real', 'dsm_control'):
    r = R[k]; print(k, r['transitions'], 'relations changed:', {a: round(b, 3) for a, b in r['relations_changed_share'].items()}, 'median |dw| %.4f' % r['median_abs_dw'], 'median L1', r['median_L1'])
