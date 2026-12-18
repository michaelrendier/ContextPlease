"""The GUIDE PATH as a rule set (no statistics): from the previous constructor word or slot type, the SET of slot types allowed next.  The rule table below was written from grammar
knowledge BEFORE it was compared with any data and is not edited after the run.  Measured on the Brown test half (gold tags): the violation rate (gold next class outside the set) and the
selectivity (size of the allowed set against all classes).  Part B: where the candidate words of a basin come from: WordNet 1-hop neighbours are POS-pure; usage neighbours are not."""
import sys, collections, random
sys.path.insert(0, '/home/rendier/Projects/ThePlace/VAPMIP')
from nltk.corpus import brown, wordnet as wn
import sedenion_window as SW
CLS = {}
for c, ws in SW.RING.items():
    for w in ws: CLS.setdefault(w, c)
for w in SW.PRON: CLS.setdefault(w, 'PRON')
ALL = {'NOUN', 'VERB', 'ADJ', 'ADV', 'NUM', 'DET', 'PREP', 'CONJ', 'AUX', 'PRON', 'X'}
OPENC = {'NOUN', 'VERB', 'ADJ', 'ADV', 'NUM'}
RULES = {                                        # previous state -> allowed next classes ('END' = end of sentence)
    'START': ALL,
    'DET': {'ADJ', 'NOUN', 'NUM', 'ADV', 'X'},
    'PREP': {'DET', 'NOUN', 'ADJ', 'NUM', 'PRON', 'ADV', 'VERB', 'PREP', 'X'},
    'to':   {'VERB', 'DET', 'NOUN', 'ADJ', 'NUM', 'PRON', 'ADV', 'X'},
    'CONJ': ALL,
    'AUX':  {'VERB', 'ADV', 'AUX', 'PRON', 'DET', 'NOUN', 'ADJ', 'NUM', 'PREP', 'X'},
    'PRON': {'VERB', 'AUX', 'ADV', 'PREP', 'CONJ', 'END', 'PRON', 'DET', 'ADJ', 'NOUN', 'NUM', 'X'},
    'NOUN': {'NOUN', 'VERB', 'AUX', 'PREP', 'CONJ', 'ADV', 'END', 'PRON', 'DET', 'NUM', 'X'},
    'VERB': ALL | {'END'},
    'ADJ':  {'NOUN', 'ADJ', 'CONJ', 'PREP', 'END', 'ADV', 'NUM', 'X'},
    'ADV':  ALL | {'END'},
    'NUM':  {'NOUN', 'ADJ', 'PREP', 'CONJ', 'END', 'NUM', 'ADV', 'VERB', 'AUX', 'X'},
    'X':    ALL | {'END'},
}
tagmap = {'NOUN': 'NOUN', 'VERB': 'VERB', 'ADJ': 'ADJ', 'ADV': 'ADV', 'NUM': 'NUM'}
def cls(w, t):
    w = w.lower()
    if w in CLS: return CLS[w]
    return tagmap.get(t, 'X')
def state(w, t):
    c = cls(w, t); return 'to' if w.lower() == 'to' else c
test = []
for cat in brown.categories():
    sents = []
    for fid in brown.fileids(cat):
        for s in brown.tagged_sents(fid, tagset='universal'):
            toks = [(w, t) for w, t in s if t != '.' and any(ch.isalnum() for ch in w)]
            if len(toks) >= 3: sents.append(toks)
    test += sents[len(sents) // 2:]
viol = collections.Counter(); tot = collections.Counter(); size = collections.defaultdict(list); examples = collections.defaultdict(collections.Counter)
for toks in test:
    prev = 'START'
    for i, (w, t) in enumerate(toks + [('', 'END')]):
        g = 'END' if t == 'END' else cls(w, t)
        allowed = RULES[prev]; tot[prev] += 1; size[prev].append(len(allowed))
        if g not in allowed and g != 'X':
            viol[prev] += 1; examples[prev][(toks[i - 1][0].lower() if i else '<s>', w.lower(), g)] += 1
        if t != 'END': prev = state(w, t)
N = sum(tot.values()); V = sum(viol.values())
print('positions %d  violations %d (%.2f%%)' % (N, V, 100 * V / N))
print('%-6s %8s %9s %9s %s' % ('state', 'n', 'viol %', 'allowed', ' (of 12 classes incl. END)'))
for s in RULES:
    if tot[s]: print('%-6s %8d %8.2f%% %9.1f  %s' % (s, tot[s], 100 * viol[s] / tot[s], sum(size[s]) / len(size[s]), examples[s].most_common(3)))
print('mean allowed-set size over all positions: %.2f of 12' % (sum(sum(v) for v in size.values()) / N))
# Part B: basin composition
import re
nouns = [w for w, c in collections.Counter(w.lower() for w, t in brown.tagged_words(tagset='universal') if t == 'NOUN' and w.isalpha()).most_common(600)][100:400]
POSCOMP = collections.Counter(); n_wn = 0
for w in nouns:
    s = wn.synsets(w, 'n')
    if not s: continue
    syn = s[0]; rel = set()
    for m in ('hypernyms', 'instance_hypernyms', 'hyponyms', 'instance_hyponyms', 'member_holonyms', 'substance_holonyms', 'part_holonyms', 'member_meronyms', 'substance_meronyms', 'part_meronyms', 'attributes', 'entailments', 'causes', 'also_sees', 'verb_groups', 'similar_tos', 'topic_domains', 'region_domains', 'usage_domains'):
        rel |= set(getattr(syn, m)())
    for r in rel: POSCOMP[('a' if r.pos() == 's' else r.pos())] += 1; n_wn += 1
print('\nB. basin of a noun, WordNet 1 hop over the 19 relations (first sense of %d frequent nouns): %d related synsets: %s' % (len(nouns), n_wn, {k: '%.1f%%' % (100 * v / n_wn) for k, v in POSCOMP.items()}))
words = [(w.lower(), t) for w, t in brown.tagged_words(tagset='universal')[:600000]]
pos_of = {}
cnt = collections.Counter(); wp = collections.defaultdict(collections.Counter)
for w, t in words: wp[w][t] += 1; cnt[w] += 1
co = collections.defaultdict(collections.Counter); total = len(words)
idx = {w: i for i, (w, t) in enumerate(words)}
for i, (w, t) in enumerate(words):
    if w in nouns:
        for j in range(max(0, i - 3), min(total, i + 4)):
            if j != i and words[j][0].isalpha(): co[w][words[j][0]] += 1
comp = collections.Counter(); nb = 0
for w in nouns:
    if w not in co: continue
    # neighbours ranked by PMI-like score (count / corpus frequency), content words only
    cands = [(c / (cnt[x] ** 0.5), x) for x, c in co[w].items() if c >= 2 and x not in SW.CLOSED]
    for _, x in sorted(cands, reverse=True)[:100]:
        comp[wp[x].most_common(1)[0][0]] += 1; nb += 1
print('   basin of the same nouns from usage (words within +-3 in Brown, top 100 by count/sqrt(freq)): %d neighbours: %s' % (nb, {k: '%.1f%%' % (100 * v / nb) for k, v in comp.most_common(6)}))
