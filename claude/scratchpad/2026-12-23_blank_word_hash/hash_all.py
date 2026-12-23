"""Hash every (lemma, synset) row of the paper's WordNet context map into its blank word: full_addr = next_prime(spelling_code x context_code). Run with the ValaQuenta venv.
Writes hashed.tsv.gz next to this file: lemma, synset, pos, class_vec, full_addr, delta."""
import gzip, os, sys, time
from multiprocessing import Pool
import gmpy2
from gmpy2 import mpz

HERE = os.path.dirname(os.path.abspath(__file__))
MAP = '/home/rendier/Projects/ThePlace/VAPMIP/FourthAgePaper/ScalarContextPropagation/map/scalar_context_map.tsv.gz'
SIEVE = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
LETTER_PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71]
CP = [73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167]

def spelling_code(word):
    code = mpz(1)
    for i, ch in enumerate(w for w in word.lower() if w.isalpha() and w.isascii()):
        code *= mpz(LETTER_PRIMES[i % 20]) ** (ord(ch) - 96)
    return code

def is_prime(n):                              # the paper's test: small-prime division, then the strong probable-prime test to the same 12 bases
    if n < 2: return False
    for p in SIEVE:
        if n % p == 0: return n == p
    return all(gmpy2.is_strong_prp(n, a) for a in SIEVE)

def next_prime(n):
    n = max(mpz(2), n)
    if n == 2: return n
    if n % 2 == 0: n += 1
    while not is_prime(n): n += 2
    return n

def work(chunk):
    out = []
    for lem, syn, pos, vec in chunk:
        c = mpz(1)
        for p, e in zip(CP, (int(x) for x in vec.split(','))): c *= mpz(p) ** e
        full = spelling_code(lem) * c
        a = next_prime(full)
        out.append(f'{lem}\t{syn}\t{pos}\t{vec}\t{a}\t{a - full}')
    return out

if __name__ == '__main__':
    rows, seen = [], set()
    with gzip.open(MAP, 'rt') as f:
        next(f)
        for line in f:
            t = line.rstrip('\n').split('\t')
            if (t[0], t[2]) not in seen:
                seen.add((t[0], t[2])); rows.append((t[0], t[2], t[1], t[8]))
    print('unique (lemma, synset) rows', len(rows), flush=True)
    chunks = [rows[i:i + 500] for i in range(0, len(rows), 500)]
    t0 = time.time(); n = 0
    with Pool(13) as pool, gzip.open(os.path.join(HERE, 'hashed.tsv.gz'), 'wt') as out:
        for res in pool.imap(work, chunks):
            out.write('\n'.join(res) + '\n'); n += len(res)
            if (n // 500) % 40 == 0: print(f'{n} rows, {time.time() - t0:.0f}s', flush=True)
    print('done', n, f'{time.time() - t0:.0f}s')
