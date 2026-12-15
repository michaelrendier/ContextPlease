"""How much does the 19-relation count vector (wordnet_boxkite.context_vector) tell apart? Read-only; imports VAPMIP code, writes nothing there."""
import sys, collections, math
sys.path.insert(0, '/home/rendier/Projects/ThePlace/VAPMIP')
from nltk.corpus import wordnet as wn
import wordnet_boxkite as wb
vecs = {}
for s in wn.all_synsets():
    vecs[s.name()] = tuple(wb.context_vector(s))
n = len(vecs)
cnt = collections.Counter(vecs.values())
print('synsets', n, 'distinct 19-vectors', len(cnt), 'fraction distinct %.4f' % (len(cnt) / n))
sizes = collections.Counter(cnt.values())
print('largest classes (synsets sharing one vector):', cnt.most_common(5)[0][1], 'top5 sizes', [c for _, c in cnt.most_common(5)])
H = -sum(c / n * math.log2(c / n) for c in cnt.values())
print('entropy of the vector over synsets: %.2f bits (max %.2f if all distinct)' % (H, math.log2(n)))
print('synsets alone in their class: %d (%.1f%%)' % (sizes[1], 100 * sizes[1] / n))
print('RELATION_METHODS', wb.RELATION_METHODS)
# per-dimension nonzero rate
nz = [sum(1 for v in vecs.values() if v[i]) / n for i in range(len(wb.RELATION_METHODS))]
print('nonzero rate by relation:', {m: round(x, 3) for m, x in zip(wb.RELATION_METHODS, nz)})
