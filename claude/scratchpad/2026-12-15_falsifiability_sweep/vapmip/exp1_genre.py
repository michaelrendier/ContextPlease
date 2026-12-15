"""Does the Monad's sentence reading (sentence_context.build_sentence_context: the SUM of first-synset 19-relation vectors) carry topical information?
Independent labels: the Brown corpus genre of each 60-token window. Baselines: lexicographer-file bag of the same first synsets (45 dims), bag of words (3000), shuffled labels (null).
5-fold stratified CV, logistic regression. Read-only."""
import sys, random, collections
sys.path.insert(0, '/home/rendier/Projects/ThePlace/VAPMIP')
import numpy as np
from nltk.corpus import brown, wordnet as wn
import sentence_context as sc, wordnet_boxkite as wb
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import CountVectorizer
CATS = ['news', 'religion', 'science_fiction', 'romance', 'learned', 'hobbies']
W, PER = 60, 250
rng = random.Random(1)
windows, labels = [], []
for c in CATS:
    toks = [w.lower() for w in brown.words(categories=c)]
    starts = list(range(0, len(toks) - W, W)); rng.shuffle(starts)
    for s in starts[:PER]:
        windows.append(toks[s:s + W]); labels.append(c)
y = np.array(labels)
cache = {}
def syn(w):
    if w not in cache: cache[w] = sc.resolve_word_synset(w)
    return cache[w]
M19, L45, FR = [], [], []
lex = sorted({s.lexname() for s in wn.all_synsets()})
li = {n: i for i, n in enumerate(lex)}
for win in windows:
    v = np.zeros(19); l = np.zeros(len(lex)); n = 0
    for w in win:
        s = syn(w) if w.isalpha() else None
        if s is None: continue
        v += np.array(wb.context_vector(s)); l[li[s.lexname()]] += 1; n += 1
    M19.append(v / max(n, 1)); L45.append(l / max(n, 1)); FR.append([n / W])
X = {'monad 19-vector (mean)': np.array(M19), 'monad 19-vector + resolved fraction': np.hstack([np.array(M19), np.array(FR)]),
     'lexicographer file bag (45, same first synsets)': np.array(L45)}
bow = CountVectorizer(max_features=3000).fit_transform([' '.join(w) for w in windows]).toarray().astype(float)
X['bag of words (3000)'] = bow
skf = StratifiedKFold(5, shuffle=True, random_state=0)
print('classes', CATS, 'windows', len(y), 'chance %.3f' % (1 / len(CATS)))
for name, F in X.items():
    clf = make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000))
    acc = cross_val_score(clf, F, y, cv=skf).mean()
    ys = y.copy(); np.random.RandomState(0).shuffle(ys)
    null = cross_val_score(make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000)), F, ys, cv=skf).mean()
    print('%-52s dims %4d  accuracy %.3f   shuffled-label null %.3f' % (name, F.shape[1], acc, null))
