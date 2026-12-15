"""The shape of VerbNet 3.x's 44 syntactic skeletons: alphabet, prefix structure, subsequence order, frequency law. Read-only."""
import collections, math, itertools, warnings; warnings.filterwarnings('ignore')
from nltk.corpus import LazyCorpusLoader
from nltk.corpus.reader.verbnet import VerbnetCorpusReader
vn = LazyCorpusLoader('verbnet3', VerbnetCorpusReader, r'(?!\.).*\.xml')
cnt = collections.Counter()
for c in vn.classids():
    for f in vn.vnclass(c).findall('FRAMES/FRAME'):
        cnt[tuple(e.tag for e in f.findall('SYNTAX/*'))] += 1
sk = sorted(cnt, key=lambda s: -cnt[s]); N = sum(cnt.values())
print('frames', N, 'skeletons', len(sk), 'alphabet', sorted({t for s in sk for t in s}))
print('first symbol always NP:', all(s[0] == 'NP' for s in sk), '| VERB appears exactly once in every skeleton:', all(s.count('VERB') == 1 for s in sk))
pos = collections.Counter(s.index('VERB') for s in sk); print('VERB position (0-based) over skeletons:', dict(pos))
L = collections.Counter(len(s) for s in sk); print('length distribution (symbols):', dict(sorted(L.items())))
# prefix tree
nodes = {()}; 
for s in sk:
    for i in range(1, len(s) + 1): nodes.add(s[:i])
print('prefix tree: nodes', len(nodes), 'leaves', sum(1 for n in nodes if not any(m[:len(n)] == n and len(m) > len(n) for m in nodes)), 'depth', max(len(s) for s in sk))
# subsequence order (a slot deleted gives a smaller skeleton)
def sub(a, b):
    it = iter(b); return all(x in it for x in a)
less = {(a, b) for a in sk for b in sk if a != b and sub(a, b)}
cover = {(a, b) for (a, b) in less if not any((a, c) in less and (c, b) in less for c in sk)}
print('subsequence order: comparable pairs', len(less), 'covering edges (Hasse)', len(cover), 'minimal elements', [' '.join(s) for s in sk if not any((t, s) in less for t in sk)])
maxch = max(len(c) for c in [list(itertools.chain([s], [])) for s in sk])
# frequency law
fr = sorted(cnt.values(), reverse=True)
xs = [math.log(i + 1) for i in range(len(fr))]; ys = [math.log(v) for v in fr]
mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
H = -sum(v / N * math.log2(v / N) for v in fr)
print('rank-frequency log-log slope %.2f (Zipf = -1)   entropy %.2f bits (max %.2f)   top1 %.0f%% top5 %.0f%% top10 %.0f%%' % (slope, H, math.log2(len(fr)), 100 * fr[0] / N, 100 * sum(fr[:5]) / N, 100 * sum(fr[:10]) / N))
print('all 44, by frequency:')
for s in sk: print('  %4d  %s' % (cnt[s], ' '.join(s)))
# can one expression generate them: NP VERB (NP|PREP NP|ADV|ADJ...)*
core = {'NP', 'PREP'}
rest = [s[s.index('VERB') + 1:] for s in sk]
pure = [r for r in rest if set(r) <= core]
print('skeletons whose tail uses only NP and PREP:', len(pure), 'of', len(sk), '; other tail symbols:', collections.Counter(t for r in rest for t in r if t not in core))
