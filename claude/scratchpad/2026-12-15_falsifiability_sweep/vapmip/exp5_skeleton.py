"""The sentence skeleton in WordNet and VerbNet: (a) how much of running text is the closed-class skeleton and does WordNet have it; (b) what VerbNet 3.x frames look like as skeletons;
(c) the skeleton licensed for 'read' by WordNet frame strings and by VerbNet classes. Read-only."""
import collections, warnings; warnings.filterwarnings('ignore')
from nltk.corpus import brown, wordnet as wn
from nltk.corpus import LazyCorpusLoader
from nltk.corpus.reader.verbnet import VerbnetCorpusReader
toks = [(w.lower(), t) for w, t in list(brown.tagged_words(tagset='universal'))[:200000] if w.isalpha()]
tot = len(toks); by = collections.Counter(t for _, t in toks)
print('tokens', tot); closed = ('DET', 'ADP', 'CONJ', 'PRON', 'PRT')
print('closed-class tokens: %.1f%%' % (100 * sum(by[t] for t in closed) / tot))
for t in list(closed) + ['NOUN', 'VERB', 'ADJ', 'ADV']:
    ws = [w for w, tt in toks if tt == t]
    has = sum(1 for w in ws if wn.synsets(w))
    firstpos = collections.Counter(wn.synsets(w)[0].pos() for w in ws if wn.synsets(w))
    print('%-5s share %5.1f%%  has a WordNet entry %5.1f%%  first synset POS %s' % (t, 100 * by[t] / tot, 100 * has / len(ws), dict(firstpos)))
leak = collections.Counter(w for w, t in toks if t in closed and wn.synsets(w))
print('closed-class words that WordNet DOES list (they leak into the reader as content words):', leak.most_common(18))
vn = LazyCorpusLoader('verbnet3', VerbnetCorpusReader, r'(?!\.).*\.xml')
prim = collections.Counter(); preps = collections.Counter(); nframes = 0
for c in vn.classids():
    for f in vn.vnclass(c).findall('FRAMES/FRAME'):
        nframes += 1
        syn = f.findall('SYNTAX/*')
        seq = []
        for e in syn:
            tag = e.tag
            if tag == 'PREP':
                v = e.attrib.get('value') or ''
                for p in v.split():
                    preps[p] += 1
                seq.append('PREP')
            else: seq.append(tag)
        prim[' '.join(seq)] += 1
print('\nVerbNet 3.x frames', nframes, 'distinct syntactic skeletons', len(prim), 'distinct prepositions named in frames', len(preps))
print('top skeletons:', prim.most_common(10))
print('prepositions:', [p for p, _ in preps.most_common(25)])
print('\nWordNet sentence-frame templates (the 35):')
fr = {}
for s in wn.all_synsets('v'):
    for l in s.lemmas():
        for i, st in zip(l.frame_ids(), l.frame_strings()): fr[i] = st
print([fr[i] for i in sorted(fr)][:12], '...')
print('\nread: WordNet frames per verb sense'); 
for s in wn.synsets('read', 'v')[:4]:
    l = [x for x in s.lemmas() if x.name() == 'read'][0]; print(' ', s.name(), l.frame_strings())
print('read: VerbNet classes and their frame skeletons')
for c in vn.classids('read'):
    sk = []
    for f in vn.vnclass(c).findall('FRAMES/FRAME'):
        sk.append(' '.join((e.tag + ('[' + e.attrib.get('value', '') + ']' if e.tag == 'PREP' else '')) for e in f.findall('SYNTAX/*')))
    print(' ', c, sk[:6])
