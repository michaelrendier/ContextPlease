"""Unsupervised WordNet-only word-sense tagger: personalised PageRank over the graph of the 19 relations (the paper's own relation set), context = the sentence and its neighbours.
No sense frequencies, no sense order, no training on sense-tagged text. The only pre-trained component is NLTK's part-of-speech tagger (used for new text, not for the SemCor test, which uses gold part of speech).
Ties are broken by a seeded random choice, NOT by WordNet's sense order (that order is SemCor's own frequency order, which would leak the test answers)."""
import os, pickle, random
import numpy as np
import nltk
from scipy import sparse
for _p in (os.environ.get('NLTK_DATA'), '/home/rendier/Projects/ThePlace/NonRepository/nltk_data'):
    if _p: nltk.data.path.insert(0, _p)
from nltk.corpus import wordnet as wn

HERE = os.path.dirname(os.path.abspath(__file__))
REL = ['hypernyms', 'instance_hypernyms', 'hyponyms', 'instance_hyponyms', 'member_holonyms', 'substance_holonyms', 'part_holonyms', 'member_meronyms', 'substance_meronyms',
       'part_meronyms', 'attributes', 'entailments', 'causes', 'also_sees', 'verb_groups', 'similar_tos', 'topic_domains', 'region_domains', 'usage_domains']
CACHE = os.path.join(HERE, 'wn_graph.pkl')

def build_graph():
    if os.path.exists(CACHE): return pickle.load(open(CACHE, 'rb'))
    syns = list(wn.all_synsets()); idx = {s.name(): i for i, s in enumerate(syns)}; rows, cols = [], []
    for s in syns:
        i = idx[s.name()]
        for r in REL:
            for t in getattr(s, r)():
                j = idx[t.name()]; rows += [i, j]; cols += [j, i]
    A = sparse.csr_matrix((np.ones(len(rows), dtype=np.float32), (rows, cols)), shape=(len(syns),) * 2); A.data[:] = 1.0
    deg = np.asarray(A.sum(axis=0)).ravel(); deg[deg == 0] = 1
    P = (A @ sparse.diags(1.0 / deg)).tocsr().astype(np.float32)           # column-stochastic
    G = {'names': [s.name() for s in syns], 'idx': idx, 'P': P}
    pickle.dump(G, open(CACHE, 'wb')); return G

def ppr(P, p, alpha=0.85, iters=25):
    r = p.copy()
    for _ in range(iters): r = alpha * (P @ r) + (1 - alpha) * p
    return r

def candidates(lemma, pos, G):
    return [G['idx'][s.name()] for s in wn.synsets(lemma, pos)]

def tag_window(items, G, rng):
    """items: list of (key, candidate idx list). Returns {key: (chosen idx, confidence, method)}."""
    n = G['P'].shape[0]; p = np.zeros(n, dtype=np.float32)
    for _, c in items:
        for j in c: p[j] += 1.0 / len(c)
    p /= max(p.sum(), 1e-12); r = ppr(G['P'], p)
    out = {}
    for key, c in items:
        if len(c) == 1: out[key] = (c[0], 1.0, 'mono'); continue
        sc = [(float(r[j]), rng.random(), j) for j in c]; sc.sort(reverse=True)
        best, second = sc[0][0], sc[1][0]
        out[key] = (sc[0][2], (best - second) / best if best > 0 else 0.0, 'ppr' if best > 0 else 'none')
    return out
