"""Assemble the sense-tagging corpora under VAPMIP/Currentwork/SenseTagged (local only). Rules written here, not tuned:
- wiki_physics: all 526 Wikipedia physics-article PDFs of Ptolemy2/media/docs/wikiGroupPdfs; per group the longest articles until the group reaches 90,000 words; groups in the order below.
- chemistry_general: Ptolemy2/media/docs/pdfs/GeneralChemistry.pdf (417 pages).
- chemistry_organic_academic: the textbook/academic items of Documents/Herbs-Medicine-Health/Organic (the how-to synthesis, extraction and growing guides are NOT used).
- sep_maths: the longest Stanford Encyclopedia of Philosophy entries on mathematics until 225,000 words (philosophy of mathematics; to be superseded by the Wikipedia mathematics dump)."""
import os, re, subprocess, json
T = '/home/rendier/Projects/ThePlace/VAPMIP/Currentwork/SenseTagged'
P2 = '/home/rendier/Projects/ThePlace/Ptolemy2/media/docs'
def pdf2txt(path):
    return subprocess.run(['pdftotext', path, '-'], capture_output=True, text=True, errors='replace').stdout
src = {}
# physics
order = ['Classical_mechanics', 'Electromagnetism', 'Statistical mechanics', 'Thermodynamics', 'Physical_cosmology']; chunks = []; src['wiki_physics'] = []
for g in order:
    d = f'{P2}/wikiGroupPdfs/{g}'; items = []
    for f in sorted(os.listdir(d)):
        t = pdf2txt(f'{d}/{f}'); items.append((len(t.split()), f, t))
    items.sort(reverse=True, key=lambda x: x[0]); tot = 0
    for n, f, t in items:
        if tot >= 90000: break
        tot += n; chunks.append(t); src['wiki_physics'].append((g, f, n))
    print(g, 'articles', len(items), 'taken words', tot, flush=True)
open(f'{T}/wiki_physics.txt', 'w').write('\n\n'.join(chunks))
# chemistry
open(f'{T}/chemistry_general.txt', 'w').write(pdf2txt(f'{P2}/pdfs/GeneralChemistry.pdf'))
O = '/home/rendier/Documents/Herbs-Medicine-Health/Organic'; acad = ['reaction-of-alcohols.pdf', '[MDMA]MDMA Neurochemistry.pdf', 'polysaccharidecomplexes.pdf']
open(f'{T}/chemistry_organic_academic.txt', 'w').write('\n\n'.join(pdf2txt(f'{O}/{f}') for f in acad)); src['chemistry_organic_academic'] = acad
# maths (SEP)
D = '/home/rendier/Documents/Collections/StanfordEncyclopedia/text'; files = sorted(os.listdir(D))
math = [f for f in files if re.search(r'mathemat|geometry|set-theory|infinit|number|continuum|calculus|algebra|logic-', f)]
g = sorted(((len(open(f'{D}/{f}', errors='replace').read().split()), f) for f in math), reverse=True); out = []; tot = 0
for n, f in g:
    if tot >= 225000: break
    out.append((n, f)); tot += n
open(f'{T}/sep_maths.txt', 'w').write('\n\n'.join(open(f'{D}/{f}', errors='replace').read().rstrip() for _, f in out)); src['sep_maths'] = out
json.dump(src, open(f'{T}/corpora_sources.json', 'w'), indent=1)
for n in ('wiki_physics', 'chemistry_general', 'chemistry_organic_academic', 'sep_maths'): print(n, len(open(f'{T}/{n}.txt', errors='replace').read().split()), 'words')
