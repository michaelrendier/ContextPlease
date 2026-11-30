#!/usr/bin/env python3
"""build_index.py (2026-11-21): writes ThePlace/galleries/index.html, the single entry point to every gallery.
The page is static; at load time it FETCHES each image gallery's page (same origin, served from ThePlace root) and reads that gallery's embedded data to build one searchable catalog.
So the index file itself holds no image data: the proprietary VAPMIP galleries are linked and read at run time, never copied into it.
usage: python3 build_index.py   (then ./serve_all.sh)"""
import os, sys, json, base64
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import contact; ROOT = os.path.expanduser("~/Projects/ThePlace"); OUT = os.path.join(ROOT, "galleries")
fav = open(os.path.join(HERE, "favicon_datauri.txt")).read().strip()
IMG = [("Abrikosov Atlas Gallery", "AbrikosovTree/image_gallery/Abrikosov_Atlas_Gallery.html", 8767, False),
       ("Ainulindalë Gallery", "Ainulindale/image_gallery/Ainulindale_Gallery.html", 8768, False),
       ("Riemann–Fermat Atlas Gallery", "RiemannHypothesisProof/image_gallery/Riemann_Fermat_Atlas_Gallery.html", 8769, False),
       ("Generational Lineage Gallery", "GenerationalLineage/image_gallery/Generational_Lineage_Gallery.html", 8770, False),
       ("Sedenion Spectral Relativity Gallery", "SedenionSpectralRelativity/image_gallery/Sedenion_Spectral_Relativity_Gallery.html", 8771, False),
       ("VAPMIP Gallery", "VAPMIP/image_gallery/VAPMIP_Gallery.html", 8772, True),
       ("Holcus 16D Paths Gallery", "VAPMIP/holcus_paths_gallery/Holcus_16D_Paths_Gallery.html", 8773, True)]
INTER = [("Scaffold Gallery", "BulletCluster/scaffolds/gallery.html", "BulletCluster", "every JWST scaffold, raw beside false colour, with selectable shear (JWST) and real-polarization (HST) vector overlays; Bullet Cluster, Crab Nebula, HE 0435, Pillars of Creation", 8765),
         ("Scaffold overlay report", "BulletCluster/scaffolds/overlay_report.html", "BulletCluster", "the shear image and the polarization image for each scaffold, side by side", 8765),
         ("Pillars of Creation shear field", "BulletCluster/scaffolds/overlays/viewers/Pillars_shear.html", "BulletCluster", "zoomable SVG: vector field over the whole composite with faint field lines", 8765),
         ("Crab Nebula polarization field", "BulletCluster/scaffolds/overlays/viewers/Crab_polarization.html", "BulletCluster", "zoomable SVG: harpoon vectors and field lines over the HST-covered area", 8765),
         ("Equation Space Gallery", "SedenionSpectralRelativity/EquationSpace/gallery/equation_space_gallery.html", "SedenionSpectralRelativity", "the two equation catalogs with their sedenion locations; the F = ma tree; the units lattice; the Niemeier/Monster threshold and the prime race mod 16", 8766)]
import importlib.util, re as _re, html as _html
_VQ = os.path.join(ROOT, "ValaQuenta", "gallery")
_VQPORT = {"hrb": 8790, "t32_nilpotency": 8791, "hypergon_constructibility": 8792, "box_kite": 8793, "add_scale_sign": 8794, "bracketing_firing_order": 8795, "relativity": 8796,
           "tier8_sedenion": 8797, "pi_derivations": 8798, "circle_atlas": 8799, "inversion": 8800, "derivation_chain": 8801, "oblique_gear": 8802}
def _vq_gallery_index():
    spec = importlib.util.spec_from_file_location("vq_gallery_index", os.path.join(_VQ, "build_index.py")); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
def vq_entries():
    """Every ValaQuenta engine gallery (NOT the Clay Millennium Problems gallery, which is a gallery of its own), read from the galleries' own index pages so that the list cannot drift."""
    gi = _vq_gallery_index(); out = []
    for d, n, name in gi.ENGINES:
        title, sub, pages = gi.read(d)
        sub = _re.sub(r"^ValaQuenta engines? [^.]*?(?:\)|[0-9a-z_]+)[.,]? (?=[A-Z])", "", sub)
        out.append((title, f"ValaQuenta/gallery/{d}/index.html", "ValaQuenta", f"engine {n} ({name}): {len(pages)} pages. " + (sub[:240] + ("…" if len(sub) > 240 else "")), _VQPORT[d]))
    return out
INTER += vq_entries()
def clay_cfg():
    """The Clay Millennium Problems gallery: its own place on the central page, with one card per problem (statement and pages), read from the gallery's own index page. It is a ValaQuenta engine (clay_millennium) and belongs to no repository gallery page."""
    s = open(os.path.join(_VQ, "clay_millennium", "index.html"), encoding="utf-8").read(); probs = []
    for key, body in _re.findall(r'<section class="box" id="([a-z]+)">(.*?)</section>', s, _re.S):
        t = _re.search(r"<h2>(.*?)</h2>", body, _re.S).group(1); st = _re.search(r'<div class="stmt">(.*?)</div>', body, _re.S).group(1)
        pg = [(h, _re.sub(r"<[^>]+>", "", tt)) for h, tt in _re.findall(r'<a href="([^"]+\.html)"><b>(.*?)</b></a>', body, _re.S)]
        probs.append(dict(key=key, title=_html.unescape(_re.sub(r"<[^>]+>", "", t)), statement=_html.unescape(_re.sub(r"</?(?:b|i|em|sub|sup|code|br)(?:\s[^>]*)?>", "", _re.sub(r"<a [^>]*>.*?</a>", "", st, flags=_re.S))).replace("  ", " ").strip(), pages=pg))
    return dict(name="Clay Millennium Problems Gallery", page="ValaQuenta/gallery/clay_millennium/index.html", dir="ValaQuenta/gallery/clay_millennium/", port=8803, problems=probs,
                blurb="The seven Clay Millennium Problems, each with the statement of the problem and its own interactive pages: Canvas 2D, no libraries, every number recomputed in the browser and compared with the Python engine. The engine is clay_millennium (version 0.2); each problem also has its own paper and code flow chart.")
CLAY = clay_cfg()
ATL = [("Riemann–Fermat Atlas", "the UNS space containing the Two Trees and the ζ pathway: sphere, wheels, springs, extinction flow, nodal ladder, heartbeat, prime pathway", "RiemannHypothesisProof/rhp/atlas_riemann_fermat/", "Riemann–Fermat Atlas Gallery"),
       ("Box-Kite Atlas (sedenion)", "the 42-vertex, 84-edge graph of the seven box-kites (seven disjoint octahedra; e₀ lies outside the geometry)", "ValaQuenta/gallery/box_kite/ (five pages: octahedron, the 42 as seven octahedra, Fano and PG(3,2), associator, group)", "Box-Kite Gallery"),
       ("Abrikosov Zero-Divisor-Tree Atlas", "the zero-divisor propagation T16…T512, radial tree", "AbrikosovTree/render/atlas_abrikosov_zd_tree/", "Abrikosov Atlas Gallery"),
       ("Abrikosov CD-Tower Lattice Atlas", "the Two Trees on each Cayley–Dickson plane ℝ→𝕊→T₈₁₉₂", "AbrikosovTree/render/atlas_abrikosov_cd_lattice/", "Abrikosov Atlas Gallery"),
       ("Abrikosov CD-Tower UNS Atlas", "the same planes in native (UNS) coordinates", "AbrikosovTree/render/atlas_abrikosov_cd_uns/", "Abrikosov Atlas Gallery"),
       ("Circle Atlas", "every viewport through which the mathematics meets a circle (TheInterface paper)", "FourthAgePapers/TheInterface (branch; no image set yet)", "")]
def render(base, site, local, repos, inter, out_paths):
    cfg = dict(base=base, site=site, local=local, repos=repos, img=[dict(name=n, page=p, port=po, proprietary=pr) for n, p, po, pr in IMG],
               inter=[dict(name=n, page=p, repo=r, blurb=b, port=po) for n, p, r, b, po in inter], clay=CLAY, atlases=[dict(name=n, maps=m, where=w, gallery=g) for n, m, w, g in ATL])
    tpl = open(os.path.join(HERE, "index_template.html")).read().replace("/*CFG*/", json.dumps(cfg, ensure_ascii=False)).replace("%%FAVICON%%", fav).replace("%%CT_CSS%%", contact.CSS).replace("%%CT_TOP%%", contact.top()).replace("%%CT_BOTTOM%%", contact.bottom())
    for p in out_paths: os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w").write(tpl)
if __name__ == "__main__":
    repos = json.load(open(os.path.join(HERE, "site", "repos.json"))) if os.path.exists(os.path.join(HERE, "site", "repos.json")) else []
    render("../", "../michaelrendier.github.io/", True, repos, INTER, [os.path.join(OUT, "index.html"), os.path.join(HERE, "index.html")])
    open(os.path.join(OUT, "favicon.png"), "wb").write(base64.b64decode(fav.split(",", 1)[1]))
sh = os.path.join(OUT, "serve_all.sh")
open(sh, "w").write('''#!/bin/bash
# One server for every gallery: serves ~/Projects/ThePlace on 127.0.0.1:8760 (loopback only) and opens the index. Stop with: pkill -f "http.server 8760"
PORT=${1:-8760}; ROOT="$(cd "$(dirname "$0")/.." && pwd)"
curl -s -o /dev/null "http://127.0.0.1:$PORT/galleries/favicon.png" || { nohup python3 -m http.server "$PORT" --bind 127.0.0.1 --directory "$ROOT" >/dev/null 2>&1 & sleep 1; }
xdg-open "http://127.0.0.1:$PORT/galleries/index.html" >/dev/null 2>&1
''')
os.chmod(sh, 0o755); print("wrote", os.path.join(OUT, "index.html"), "and", sh)
