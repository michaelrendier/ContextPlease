import nbformat as nbf
from nbformat.v4 import new_notebook, new_code_cell as C, new_markdown_cell as T
from nbclient import NotebookClient
cells=[T("# 31 · De Marrais box-kites\nEngine `engines/sedenion_algebra/demarrais_boxkite`. Sources: R. P. C. de Marrais, arXiv math/0011260, math/0207003, math/0403113, math/0603281, math/0703745, 0704.0026, 0704.0112, 0804.3416."),
 C("import sys, os\nsys.path.insert(0, os.path.abspath('../../..'))\nfrom ValaQuenta.engines.sedenion_algebra.demarrais_boxkite import maths as M\nfrom ValaQuenta.engines.sedenion_algebra.demarrais_boxkite import DeMarraisBoxKiteModule\nm = DeMarraisBoxKiteModule()\nlen(m.formulary())")]
runs=[("The table, built by doubling",["sum(M.table()[i, j] != M.demarrais_product(i, j) for i in range(16) for j in range(16))  # against his own routine","M.rule_triplets() == {t[t.index(min(t)):] + t[:t.index(min(t))] for t in M.skeleton()['lines']}"]),
 ("Sizes",["M.counts()"]),
 ("One box-kite",["M.box_kite(1)","M.sail(1, 'ABC')","M.strut(1, 'AF')","M.assessor(3, 10)","M.emanation((3, 10, 1), (6, 15, -1))","M.emanation_table(1)"]),
 ("Closed chains",["[(c['length'], c['assessors'], c['minus'], c['count']) for c in M.classify(1)]","{k: len(v) for k, v in M.named(1).items()}"]),
 ("Planes, lariats, switching yard",["M.hyperplane(1, 'A')['dimension']","[(x['case'], x['all_zero']) for x in M.seinfeld(1)]","M.mock_octonions(1)","M.quizzical_quaternions(1, 'ABC').keys()"]),
 ("Between box-kites",["M.twist((3, 10, 1), (6, 15, -1))","M.brocade(1)['total_distinct']","M.brocade_grid()","M.goto_listing(1)","M.twist_graph()"]),
 ("PSL(2,7)",["len(M.symmetry.psl27())","M.symmetry.conjugacy_classes()","M.symmetry.generators()"]),
 ("Probe",["M.probe.single(M.diag_vec((3, 10, 1)))['gains']","M.probe.pair(M.vec((1, 1), (1, 10)), M.vec((1, 4), (1, 15)))"]),
 ("Findings kept on record",["M.product_classes(1)  # the 2000 lemma: 48 non-zero edge products leave the 8-ball","M.alternativity_census()  # 'alternativity': true on basis units, false on general elements"]),
 ("Not built",["try:\n    M.require_sedenions(32)\nexcept NotImplementedError as e:\n    print(e)"])]
for t,cs in runs: cells.append(T("## "+t)); cells+= [C(c) for c in cs]
nb=new_notebook(cells=cells, metadata={'kernelspec':{'name':'python3','display_name':'Python 3','language':'python'}})
NotebookClient(nb, timeout=600, resources={'metadata':{'path':'notebooks/engines'}}).execute()
nbf.write(nb,'notebooks/engines/31_demarrais_boxkite.ipynb'); print('ok', len(nb.cells))
