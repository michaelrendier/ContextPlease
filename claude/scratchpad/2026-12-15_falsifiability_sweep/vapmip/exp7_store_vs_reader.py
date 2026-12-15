"""The hard-coded vocabulary: ask the C store (`ptol -M WORD`, a scratch build, read-only) for each frequent Brown word's stored part of speech and 19-vector, and compare with what the
Python reader (sentence_context.resolve_word_synset: first synset of any POS) picks.  (An earlier version of this script parsed the binary by hand with a wrong struct layout; its
numbers were discarded; this one uses the store's own reader.)"""
import sys, subprocess, re, os, collections
sys.path.insert(0, '/home/rendier/Projects/ThePlace/VAPMIP')
from nltk.corpus import brown
import sentence_context as sc, wordnet_boxkite as wb
S = '/home/rendier/Projects/ThePlace/.claude/tmp/claude-1000/s/810961865703/scratchpad/ptolc'
env = dict(os.environ, HOME=S + '/h', PTOLC_DIR=S)
cnt = collections.Counter(w.lower() for w in brown.words() if w.isalpha())
POS = {1: 'n', 2: 'v', 3: 'a', 4: 'r'}
rows = []
for w, c in cnt.most_common(900):
    out = subprocess.run([S + '/ptol', '-M', w], capture_output=True, text=True, env=env, timeout=30).stdout
    m = re.search(r'pos=(\d+)\s+vec19=\[([^\]]*)\]', out)
    s = sc.resolve_word_synset(w)
    if not m or s is None: continue
    stored_pos = POS.get(int(m.group(1)), '?'); stored_vec = [int(x) for x in m.group(2).split(',')]
    py = 'a' if s.pos() == 's' else s.pos()
    rows.append((w, stored_pos, py, stored_vec, wb.context_vector(s), wb.raw_context_vector(s)))
n = len(rows)
print('frequent Brown words in both stores (top 900 by frequency):', n)
print('stored POS == Python first-synset POS: %.1f%%' % (100 * sum(r[1] == r[2] for r in rows) / n))
same = [r for r in rows if r[1] == r[2]]
print('among those with the same POS (%d): stored vector == compressed Python vector %.1f%%, == raw-count vector %.1f%%' % (len(same), 100 * sum(r[3] == r[4] for r in same) / len(same), 100 * sum(r[3] == r[5] for r in same) / len(same)))
print('stored POS counts:', dict(collections.Counter(r[1] for r in rows)), ' Python first-synset POS counts:', dict(collections.Counter(r[2] for r in rows)))
print('differing examples (word, stored, python):', [(r[0], r[1], r[2]) for r in rows if r[1] != r[2]][:30])
