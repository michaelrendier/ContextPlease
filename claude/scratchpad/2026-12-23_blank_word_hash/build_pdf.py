"""Build the PDF: findings (from results.json) + the full listing, word by word, sense by sense (from hashed.tsv.gz). Run with the ValaQuenta venv.
Usage: build_pdf.py <out.pdf>"""
import collections, gzip, json, os, sys, datetime
import nltk
for _p in (os.environ.get('NLTK_DATA'), '/home/rendier/Projects/ThePlace/NonRepository/nltk_data'):
    if _p: nltk.data.path.insert(0, _p)
from nltk.corpus import wordnet as wn
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.utils import simpleSplit

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
R = json.load(open(os.path.join(HERE, 'results.json')))
_MAP = {'\u2022': '-', '\u2212': '-', '\u2192': '->', '\u03a3': 'sum', '\u03a0': 'prod', '\u2265': '>=', '\u2264': '<=', '\u2248': '~', '\u2026': '...', '\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"',
        '\u2013': '-', '\u2014': '-', '\u2260': '!=', '\u03b5': 'e', '\u03b4': 'd', '\u03b3': 'g', '\u03bb': 'l', '\u03c0': 'pi', '\u2194': '<->', '\u25b6': '>', '\u00d7': 'x', '\u0142': 'l', '\u0105': 'a'}
lat = lambda s: ''.join(_MAP.get(c, c) for c in s).encode('latin-1', 'replace').decode('latin-1')

class Pager:
    def __init__(self, path):
        self.c = canvas.Canvas(path, pagesize=landscape(A4), pageCompression=1); self.W, self.H = landscape(A4); self.m = 26; self.page = 0; self.y = 0; self.newpage(first=True)
    def newpage(self, first=False):
        if not first: self.foot(); self.c.showPage()
        self.page += 1; self.y = self.H - self.m
    def foot(self):
        self.c.setFont('Helvetica', 6.5); self.c.setFillGray(0.4); self.c.drawString(self.m, 12, 'Blank-word hash of every WordNet 3.0 sense · Yoga Claude for Cody Michael Allison · 2026-12-23 · local, not published'); self.c.drawRightString(self.W - self.m, 12, f'page {self.page}'); self.c.setFillGray(0)
    def need(self, h):
        if self.y - h < self.m + 8: self.newpage()
    def text(self, s, font='Helvetica', size=9, lead=None, gray=0, indent=0, bookmark=None, level=0):
        lead = lead or size * 1.3; width = self.W - 2 * self.m - indent
        for k, ln in enumerate(simpleSplit(lat(s), font, size, width) or ['']):
            self.need(lead)
            if bookmark and k == 0: self.c.bookmarkPage(bookmark); self.c.addOutlineEntry(s[:80], bookmark, level=level)
            self.c.setFont(font, size); self.c.setFillGray(gray); self.c.drawString(self.m + indent, self.y - size, ln); self.y -= lead
        self.c.setFillGray(0)
    def gap(self, h=6): self.y -= h
    def mono(self, s, size=6.2, gray=0): self.text(s, 'Courier', size, size * 1.18, gray)

P = Pager(OUT)
E1, E2, E3 = R['E1'], R['E2'], R['E3']; C = E3['control']
pct = lambda x: f'{100 * x:.1f}%'
# ---------------------------------------------------------------- title and summary
P.text('Every WordNet sense hashed into its blank word', 'Helvetica-Bold', 20, bookmark='top')
P.text('spelling prime × context prime, word by word, sense by sense; and what hashes near what', 'Helvetica', 12, gray=0.3)
P.gap(8)
P.text('Prepared by Yoga Claude for Cody Michael Allison, 2026-12-23. Local document, not published. Data: WordNet 3.0 via NLTK as written into the paper\'s own context map (VAPMIP/FourthAgePaper/ScalarContextPropagation/map/scalar_context_map.tsv.gz). Method: ScalarContextPropagation v4.0 §5.2, §7.2, §7.4. Pre-registration written before the run: ContextPlease/claude/scratchpad/2026-12-23_blank_word_hash/PREREG.md.', size=8.5, gray=0.25)
P.gap(8)
P.text('1. Summary', 'Helvetica-Bold', 13, bookmark='summary', level=0)
S = [
 f'{E1["rows"]:,} (lemma, sense) rows were hashed: full address = next_prime(spelling_code × context_code), delta = address − product.',
 f'Distinct addresses: {E1["distinct_addresses"]:,}. Rows that share an address with another row: {E1["rows_in_collision"]:,} in {E1["collision_groups"]:,} groups ({E1["rows_beyond_first"]:,} rows beyond the first of their group). So the expectation "every sense gets a different final hash" is FALSE by that count; it was predicted from the class structure before the run.',
 'Why: the address is built from the word\'s spelling and the 19 relation COUNTS of the sense. Two senses of one word with the same count pattern get the same address. The hash cannot tell them apart; only target identities could.',
 'Collision categories (groups / rows): ' + '; '.join(f'{k}: {E1["by_category_groups"][k]:,} / {E1["by_category_rows"][k]:,}' for k in E1['by_category_groups']) + '.',
 f'Exact decode from (address, delta) alone: context exponents not recovered for {E2["context_exponents_not_recovered"]:,} rows; spelling not recovered for {E2["spelling_not_recovered_over_20_letters"]:,} rows whose lemma has more than 20 letters (the position cycle wraps, as the paper says) and for {E2["spelling_not_recovered_other"]:,} other rows. {E2["rows_whose_lemma_loses_characters_in_the_hash"]:,} rows have a lemma with characters the hash drops (case, underscore, hyphen, apostrophe, digits).',
 f'Nearness: {E3["distinct_full_codes"]:,} distinct addresses spread over ln(address) from {E3["ln_min"]:.1f} to {E3["ln_max"]:.1f}. The relative gap between adjacent addresses has median {E3["gap_median"]:.2e}; the closest pair differs by {E3["gap_min"]:.2e}. Among the {E3["real_nearest"]["K"]:,} closest pairs, {pct(E3["real_nearest"]["same_class"])} share a context class and {pct(E3["real_nearest"]["same_pos"])} a part of speech; with the classes randomly permuted (control) the figures are {pct(C["nearest"]["same_class"])} and {pct(C["nearest"]["same_pos"])}.',
]
for s in S: P.text('• ' + s, size=9, indent=8); P.gap(3)
P.gap(4)
P.text('How to read the listing (Part II): each sense is two lines. Line 1: the word (printed on its first sense), "k/n" (sense k of the word\'s n senses), the WordNet synset, part of speech, context class number (Appendix A), delta, a flag "*gN" if the address is shared (group N in Appendix C), and the WordNet gloss. Line 2: the full address, every digit.', size=8.5, gray=0.25)
# ---------------------------------------------------------------- method
P.newpage(); P.text('2. The mechanism that was run', 'Helvetica-Bold', 13, bookmark='method')
for s in [
 'Spelling (the blank word). The position of a letter chooses the prime and the letter is the exponent: spelling_code(word) = Π_i P_i^(letter_i), P_i the first 20 primes (2 … 71) by position, cycling after 20 letters; a = 1 … z = 26; case folded; every character that is not an ASCII letter is dropped. Order survives because the base depends on position. Factoring at the 20 known bases returns the letters. (Paper §5.2. Checked against the paper\'s printed cat = 2288818359375000 and act = 5149841308593750.)',
 'Context. context_code = Π_i Q_i^(e_i), Q_i the 19 primes 73 … 167 (one per WordNet relation) and e_i the compressed relation count round(log2(count + 1)). This vector (vec19) is read from the paper\'s map, not recomputed. Letter primes and context primes are disjoint, so a product splits back uniquely. (Paper §7.2.)',
 'Filling the blank. full_code = spelling_code × context_code; full_addr = next_prime(full_code) (the paper\'s test: trial division by the first 12 primes, then the strong probable-prime test to the same 12 bases, which is deterministic only below 3.3×10^24, so larger addresses are probable primes); delta = full_addr − full_code, which recovers the exact product. (Paper §7.4.)',
 'The scalar. ln(full_code) = ln(spelling_code) + L_c, where L_c = Σ e_i ln Q_i, and the windspeed w = tanh(½ ln(L_c / L_A)) is a monotone function of L_c. The scalar therefore enters the address additively in the logarithm.',
 'Every number in this document is COMPUTED by the scripts beside the PREREG, or CITED from the paper as stated. Nothing was tuned: "near" is reported as the whole distribution of relative gaps.']:
    P.text(s, size=9); P.gap(4)
# ---------------------------------------------------------------- E1
P.text('3. Collisions: does every sense get a different address?', 'Helvetica-Bold', 13, bookmark='e1')
P.mono(f'rows {E1["rows"]:,}    distinct addresses {E1["distinct_addresses"]:,}    rows in a shared address {E1["rows_in_collision"]:,}    groups {E1["collision_groups"]:,}', 7.5); P.gap(3)
for k, v in E1['by_category_groups'].items(): P.mono(f'{v:>7,} groups  {E1["by_category_rows"][k]:>7,} rows   {k}', 7.5)
P.gap(4); P.text('The 25 largest shared addresses (rows in the group, word, class number):', size=9)
for n, lem, c in E1['largest_groups']: P.mono(f'{n:>5} rows   {lem:<32} class {c}', 7.5)
P.gap(4); P.text('Reading: a class is the exact vector of 19 counts. The most common class (a leaf with exactly one parent) holds 38.6% of all senses. A word with several senses that all fall in such a class receives one address for all of them. The full list is Appendix C.', size=8.5, gray=0.25)
# ---------------------------------------------------------------- E2
P.gap(8); P.text('4. Exact recovery from (address, delta) alone', 'Helvetica-Bold', 13, bookmark='e2')
P.mono(f'context exponents not recovered       {E2["context_exponents_not_recovered"]:>8,}', 7.5)
P.mono(f'spelling not recovered, lemma > 20 letters {E2["spelling_not_recovered_over_20_letters"]:>6,}   (rows with such a lemma: {E2["lemmas_over_20_letters_rows"]:,})', 7.5)
P.mono(f'spelling not recovered, other           {E2["spelling_not_recovered_other"]:>8,}', 7.5)
P.mono(f'rows whose lemma loses characters       {E2["rows_whose_lemma_loses_characters_in_the_hash"]:>8,}   (case, "_", "-", "\'", digits: recovered spelling is the letters only)', 7.5)
P.mono(f'delta: median {E2["delta_median"]}, largest {E2["delta_max"]}', 7.5)
P.mono(f'rows whose lemma has NO ASCII letter    {E2["empty_spelling_rows"]:>8,}   (their spelling code is 1: the address is the context-only address; examples: ' + ', '.join(E2['empty_spelling_examples'][:12]) + ')', 7.5)
P.mono(f'longest address: {E2["max_address_digits"]} digits  (lemma {E2["max_address_lemma"][:50]})', 7.5)
if E2['other_examples']:
    P.gap(3); P.text('Anomalies (spelling not recovered although the lemma has at most 20 letters), first 20: lemma, synset, decoded, expected', size=8.5)
    for e in E2['other_examples']: P.mono('   ' + ' | '.join(map(str, e)), 6.8)
# ---------------------------------------------------------------- E3
P.gap(12); P.text('5. Which words hash near each other?', 'Helvetica-Bold', 13, bookmark='e3')
P.text('Nearness is the relative gap (b − a) / a between adjacent distinct addresses in sorted order. The control keeps every spelling and randomly permutes the context classes among the rows (seed 20261223), then repeats the identical measurement.', size=9); P.gap(4)
P.mono(f'{"":<34}{"real":>14}{"control":>14}', 7.5)
P.mono(f'{"distinct addresses":<34}{E3["distinct_full_codes"]:>14,}{C["distinct_full_codes"]:>14,}', 7.5)
P.mono(f'{"smallest relative gap":<34}{E3["gap_min"]:>14.2e}{C["gap_min"]:>14.2e}', 7.5)
P.mono(f'{"median relative gap":<34}{E3["gap_median"]:>14.2e}{C["gap_median"]:>14.2e}', 7.5)
for t in E3['below']: P.mono(f'{"adjacent pairs closer than " + t:<34}{E3["below"][t]:>14,}{C["below"][t]:>14,}', 7.5)
P.mono(f'{"nearest %d: share same class" % E3["real_nearest"]["K"]:<34}{pct(E3["real_nearest"]["same_class"]):>14}{pct(C["nearest"]["same_class"]):>14}', 7.5)
P.mono(f'{"nearest %d: share a part of speech" % E3["real_nearest"]["K"]:<34}{pct(E3["real_nearest"]["same_pos"]):>14}{pct(C["nearest"]["same_pos"]):>14}', 7.5)
P.mono(f'{"nearest %d: same first letter" % E3["real_nearest"]["K"]:<34}{pct(E3["real_nearest"]["same_first_letter"]):>14}{pct(C["nearest"]["same_first_letter"]):>14}', 7.5)
P.mono(f'{"ALL adjacent pairs: same class":<34}{pct(E3["real_all_adjacent_same_class"]):>14}{pct(C["all_adjacent_same_class"]):>14}', 7.5)
P.gap(5)
P.text('The 40 closest pairs (relative gap; the word and class of each; Appendix B lists 300):', size=9)
for g, a, b in R['closest_pairs'][:40]:
    P.mono(f'{g:.3e}   {a[0][0]} [{a[0][1]} c{a[0][2]}]   ~   {b[0][0]} [{b[0][1]} c{b[0][2]}]', 6.6)
# ---------------------------------------------------------------- reading
P.newpage(); P.text('6. What this shows and what it does not', 'Helvetica-Bold', 13, bookmark='reading')
for s in [
 'The address is exact and two-way for every row it can be applied to, so it is a lossless place for (word spelling, relation-count shape). It is not a place for a sense: senses of one word with the same count pattern coincide.',
 'Two addresses being close is arithmetic: ln(address) = ln(spelling) + L_c, and spellings spread over a very wide range. Whether near addresses carry related meaning is answered by the comparison with the control in Section 5, not assumed.',
 'To separate senses with the same count pattern, the address needs a part that depends on the identity of the relation targets (which hypernym, which part). That part does not exist in this construction; the paper names it as future work.',
 'Open items: the wrap past 20 letters; the characters the spelling drops; the probable-prime status of large addresses; the role of holes (a word placed at a context where no sense of it exists).']:
    P.text('• ' + s, size=9, indent=8); P.gap(3)
# ---------------------------------------------------------------- appendix A: classes
P.newpage(); P.text('Appendix A. Context classes (a class is the exact vector of 19 compressed counts)', 'Helvetica-Bold', 13, bookmark='appA')
P.mono('  id   senses  relations (name=exponent)', 6.8, 0.3)
for c in R['classes']: P.mono(f'{c["id"]:>4} {c["size"]:>8,}  {c["name"]}', 6.5)
# ---------------------------------------------------------------- appendix B: closest pairs
P.newpage(); P.text('Appendix B. The 300 closest pairs of distinct addresses', 'Helvetica-Bold', 13, bookmark='appB')
for g, a, b in R['closest_pairs']:
    P.mono(f'{g:.3e}   ' + ' / '.join(f'{x[0]} [{x[1]} c{x[2]}]' for x in a) + '   ~   ' + ' / '.join(f'{x[0]} [{x[1]} c{x[2]}]' for x in b), 6.4)
# ---------------------------------------------------------------- appendix C: collision groups
P.newpage(); P.text('Appendix C. Every shared address (group number g, class, the address once, then each word and sense that has it)', 'Helvetica-Bold', 13, bookmark='appC')
gid = {}
for k, (addr, members, cls) in enumerate(R['collision_groups'], 1):
    gid[addr] = k
    P.need(6.4 * (2 + len(members) // 3))
    P.mono(f'g{k}  class {cls}  {addr}', 5.6, 0.2)
    for i in range(0, len(members), 3): P.mono('     ' + '   '.join(f'{m[0]} ({m[1]})' for m in members[i:i + 3]), 6.0)
# ---------------------------------------------------------------- part II listing
rows = []
with gzip.open(os.path.join(HERE, 'hashed.tsv.gz'), 'rt') as f:
    for line in f:
        lem, syn, pos, vec, addr, delta = line.rstrip('\n').split('\t'); rows.append((lem, syn, pos, vec, addr, delta))
cid = {c['vec']: c['id'] for c in R['classes']}
rows.sort(key=lambda r: (r[0].lower(), r[0], r[1]))
nsense = collections.Counter(r[0] for r in rows)
P.newpage(); P.text('Part II. Every word, every sense', 'Helvetica-Bold', 14, bookmark='part2'); P.gap(2)
P.text('Alphabetical by word. Columns: word (first sense only), k/n, synset, pos, class, delta, flag, gloss; then the address.', size=8.5, gray=0.3)
cw = 0.6 * 5.6; X = lambda col: P.m + col * cw; LEAD = 6.3; WIDTH = int((P.W - 2 * P.m) / cw) - 6
prev = None; k = 0; lastL = None; t0 = datetime.datetime.now()
for ri, (lem, syn, pos, vec, addr, delta) in enumerate(rows):
    L = lem[:1].upper() if lem[:1].isalpha() else '#'
    first = lem != prev; k = 1 if first else k + 1; prev = lem
    alines = [addr[i:i + WIDTH] for i in range(0, len(addr), WIDTH)]
    P.need(LEAD * (1 + len(alines)) + 1.8)
    if L != lastL: P.c.bookmarkPage('L' + L); P.c.addOutlineEntry('Words beginning ' + L, 'L' + L, level=0); lastL = L
    try: gl = lat(wn.synset(syn).definition())
    except Exception: gl = ''
    y = P.y - 5.6; c = P.c
    if first: c.setFont('Courier-Bold', 5.6); c.drawString(X(0), y, lat(lem[:26]))
    c.setFont('Courier', 5.6); c.drawString(X(27), y, f'{k}/{nsense[lem]}'); c.drawString(X(34), y, syn[:26]); c.drawString(X(61), y, pos); c.drawString(X(63), y, f'c{cid[vec]}'); c.drawString(X(69), y, f'd={delta}')
    g = gid.get(addr)
    if g: c.setFillColorRGB(0.7, 0.1, 0.1); c.drawString(X(77), y, f'*g{g}'); c.setFillGray(0)
    c.setFillGray(0.25); c.drawString(X(86), y, gl[:max(0, WIDTH - 86)]); c.setFillGray(0)
    P.y -= LEAD
    for al in alines:
        c.setFont('Courier', 5.2); c.setFillGray(0.35); c.drawString(X(4), P.y - 5.0, al); c.setFillGray(0); P.y -= LEAD
    P.y -= 1.8
    if ri % 20000 == 0: print(ri, 'of', len(rows), 'page', P.page, (datetime.datetime.now() - t0).seconds, 's', flush=True)
P.foot(); P.c.save(); print('pages', P.page, 'size MB', round(os.path.getsize(OUT) / 1e6, 1))
