"""Sense-tag a plain-text file with the unsupervised WordNet tagger (wsd.py), window +-4 sentences. Usage: tag_text.py <in.txt> <outdir> <name>
Writes <outdir>/<name>.sensetagged.tsv.gz (one row per token), <name>.sensetagged.txt (readable), and a stats json. The input is OCR text: lines that are mostly symbols are dropped."""
import gzip, json, os, random, re, sys, time
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wsd
import nltk
from nltk.corpus import wordnet as wn
G = wsd.build_graph(); W = 4
PENN = lambda t: 'n' if t.startswith('NN') else 'v' if t.startswith('VB') else 'a' if t.startswith('JJ') else 'r' if t.startswith('RB') else None
def clean_paragraphs(text):
    paras, cur = [], []
    for line in text.split('\n'):
        s = line.strip()
        if not s:
            if cur: paras.append(' '.join(cur)); cur = []
            continue
        letters = sum(c.isalpha() for c in s); nonsp = sum(not c.isspace() for c in s)
        if letters < 3 or letters < 0.55 * nonsp: continue
        cur.append(s)
    if cur: paras.append(' '.join(cur))
    return [re.sub(r'(\w)- (\w)', r'\1\2', re.sub(r'\xad\s*', '', re.sub(r'\s+', ' ', p))) for p in paras]
def prep(path):
    text = open(path, errors='replace').read(); sents = []
    for p in clean_paragraphs(text):
        for s in nltk.sent_tokenize(p):
            toks = nltk.word_tokenize(s)
            if sum(t.isalpha() for t in toks) < 3: continue
            sents.append(toks)
    return sents
def analyse(sents):
    out = []
    for toks in sents:
        row = []
        for tok, tag in nltk.pos_tag(toks):
            pos = PENN(tag); lemma = cands = None
            if pos and tok.isalpha():
                low = tok.lower(); lemma = wn.morphy(low, pos) or low; cands = wsd.candidates(lemma, pos, G)
            row.append((tok, tag, pos, lemma, cands or None))
        out.append(row)
    return out
A = None
def work(idx_range):
    rng = random.Random(idx_range[0]); res = {}
    for i in range(*idx_range):
        items = [((d, k), t[4]) for d in range(-W, W + 1) if 0 <= i + d < len(A) for k, t in enumerate(A[i + d]) if t[4]]
        out = wsd.tag_window(items, G, rng) if items else {}
        res[i] = {k: v for (d, k), v in out.items() if d == 0}
    return res
if __name__ == '__main__':
    inp, outdir, name = sys.argv[1:4]; os.makedirs(outdir, exist_ok=True); t0 = time.time()
    sents = prep(inp); print('sentences', len(sents), 'tokens', sum(map(len, sents)), f'{time.time()-t0:.0f}s', flush=True)
    A = analyse(sents); print('analysed', f'{time.time()-t0:.0f}s', flush=True)
    n = len(A); step = 40; ranges = [(a, min(a + step, n)) for a in range(0, n, step)]
    tags = {}
    with Pool(8) as pool:
        for k, r in enumerate(pool.imap(work, ranges)):
            tags.update(r)
            if k % 25 == 0: print(f'{k}/{len(ranges)} {time.time()-t0:.0f}s', flush=True)
    names = G['names']; stats = {'sentences': n, 'tokens': 0, 'content_with_candidates': 0, 'mono': 0, 'ppr': 0, 'none': 0}
    with gzip.open(f'{outdir}/{name}.sensetagged.tsv.gz', 'wt') as f, open(f'{outdir}/{name}.sensetagged.txt', 'w') as g:
        f.write('sent\tpos_in_sent\ttoken\tpenn\twn_pos\tlemma\tsynset\tmethod\tconfidence\tn_candidates\n')
        for i, row in enumerate(A):
            line = []
            for k, (tok, tag, pos, lemma, cands) in enumerate(row):
                stats['tokens'] += 1; tg = tags[i].get(k)
                if tg:
                    j, conf, meth = tg; syn = names[j]; stats['content_with_candidates'] += 1; stats[meth] += 1
                    f.write(f'{i}\t{k}\t{tok}\t{tag}\t{pos}\t{lemma}\t{syn}\t{meth}\t{conf:.4f}\t{len(cands)}\n'); line.append(f'{tok}|{syn}' + ('' if meth == 'mono' else f'~{conf:.2f}'))
                else:
                    f.write(f'{i}\t{k}\t{tok}\t{tag}\t{pos or ""}\t{lemma or ""}\t\t\t\t\n'); line.append(tok)
            g.write(' '.join(line) + '\n')
    stats['seconds'] = round(time.time() - t0); json.dump(stats, open(f'{outdir}/{name}.stats.json', 'w'), indent=1); print(stats)
