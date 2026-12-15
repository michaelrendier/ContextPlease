"""How often does sentence_context.resolve_word_synset (wn.synsets(word)[0], any POS) read a word as the wrong part of speech?  Brown corpus, universal POS tags (human-corrected).
Also: the per-POS resolution of the 19-number vector (how many distinct vectors the verb synsets take)."""
import sys, collections, math
sys.path.insert(0, '/home/rendier/Projects/ThePlace/VAPMIP')
from nltk.corpus import brown, wordnet as wn
import sentence_context as sc, wordnet_boxkite as wb
MAP = {'NOUN': 'n', 'VERB': 'v', 'ADJ': 'a', 'ADV': 'r'}
tot = collections.Counter(); wrong = collections.Counter(); absent = collections.Counter(); has_right = collections.Counter(); wrong_has_right = collections.Counter()
ex = collections.defaultdict(collections.Counter)
for w, t in list(brown.tagged_words(tagset='universal'))[:200000]:
    if t not in MAP or not w.isalpha(): continue
    w = w.lower(); tot[t] += 1
    s = sc.resolve_word_synset(w)
    if s is None: absent[t] += 1; continue
    p = 's' if s.pos() == 's' else s.pos()
    ok = (p == MAP[t]) or (MAP[t] == 'a' and p == 's')
    right_exists = any((x.pos() == MAP[t]) or (MAP[t] == 'a' and x.pos() == 's') for x in wn.synsets(w))
    if right_exists: has_right[t] += 1
    if not ok:
        wrong[t] += 1
        if right_exists: wrong_has_right[t] += 1; ex[t][w] += 1
print('%-5s %8s %10s %12s %24s' % ('tag', 'tokens', 'no entry', 'wrong POS', 'wrong although the right POS exists'))
for t in MAP:
    print('%-5s %8d %9.1f%% %11.1f%% %14d (%.1f%% of tokens)' % (t, tot[t], 100 * absent[t] / tot[t], 100 * wrong[t] / tot[t], wrong_has_right[t], 100 * wrong_has_right[t] / tot[t]))
print('most frequent verbs read as another part of speech although a verb sense exists:', ex['VERB'].most_common(14))
print()
for pos in 'nvar':
    vs = [tuple(wb.context_vector(s)) for s in wn.all_synsets(pos)]
    c = collections.Counter(vs); n = len(vs)
    H = -sum(x / n * math.log2(x / n) for x in c.values())
    nz = [sum(1 for v in vs if v[i]) for i in range(19)]
    print('pos %s synsets %6d distinct vectors %5d entropy %.2f bits; dimensions never nonzero: %d of 19; relations used: %s' % (pos, n, len(c), H, sum(1 for x in nz if x == 0), [wb.RELATION_METHODS[i] for i in range(19) if nz[i] > 0.01 * n]))
