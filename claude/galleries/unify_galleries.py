#!/usr/bin/env python3
"""unify_galleries.py (2026-12-02): the ONE navigation contract for every gallery page of the michaelrendier GitHub domain, applied idempotently, and the check that it holds.

THE CONTRACT (visual -> gallery -> repository -> repository list):
  * a VISUAL page (inside a gallery) has in its header:   [<- <gallery>]  [<- <Repo> (repository page)]  [All galleries]
  * a GALLERY index / standalone gallery has:                              [<- <Repo> (repository page)]  [All galleries]
  * the REPOSITORY page is https://michaelrendier.github.io/gallery/<Repo>.html (built by build_site.py); it links to its galleries and to [All repositories] (the root)
  * the REPOSITORY LIST is https://michaelrendier.github.io/
Every inserted block carries the marker <!--vqnav--> so a second run changes nothing.  The look is the family the pages already share (the contact bar, the header with the theme button);
pages that carry their own inline CSS get the few rules the new links need, inline.

usage:  python3 unify_galleries.py            # apply to the pages named in TARGETS (RiemannHypothesisProof/visualizations: use ValaQuenta/gallery/standardize_other.py)
        python3 unify_galleries.py --check    # verify the chain for every gallery page found under ThePlace (offline); add --online to HEAD the github.io URLs (Mozilla UA)
"""
import html as H
import os
import re
import sys
import urllib.request

PLACE = os.path.expanduser("~/Projects/ThePlace")
SITE = "https://michaelrendier.github.io/"
MARK = "<!--vqnav-->"
UA = "Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0"
CSS = ("<style>.vqnav{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:0 8px}.vqnav a{border:1px solid var(--line,#8886);border-radius:8px;padding:3px 10px;font-size:13px;"
       "text-decoration:none;background:var(--card,transparent);color:var(--acc,inherit)}.vqnav a:hover{border-color:var(--acc,currentColor)}.vqnav-bar{max-width:1100px;margin:6px auto;padding:0 16px}</style>")


def links(repo, gallery=None):
    a = []
    if gallery:
        a.append(f'<a href="{gallery[0]}">← {H.escape(gallery[1])}</a>')
    a.append(f'<a href="{SITE}gallery/{repo}.html">← {repo} (repository page)</a>')
    a.append(f'<a href="{SITE}">All galleries</a>')
    return "".join(a)


def patch(path, repo, gallery=None, where="header_sp"):
    """Insert the nav block. where: 'header_sp' (after <span class="sp"></span> in the header), 'after_h1' (after the first </h1> in the header), 'bar' (a strip after the contact bar; for pages with no header)."""
    s = open(path, encoding="utf-8").read()
    if MARK in s:
        return "already"
    block = f'{MARK}<nav class="vqnav">{links(repo, gallery)}</nav>'
    if where == "header_sp":
        m = re.search(r"(<header[^>]*>.*?<span class=\"sp\"></span>)", s, re.S)
        if not m:
            return "no anchor"
        s = s[:m.end()] + block + s[m.end():]
    elif where == "after_h1":
        m = re.search(r"(<header[^>]*>.*?</h1>)", s, re.S)
        if not m:
            return "no anchor"
        s = s[:m.end()] + block + s[m.end():]
    else:
        m = re.search(r"(<!--ct-->.*?</div>)", s, re.S) or re.search(r"(<body[^>]*>)", s)
        if not m:
            return "no anchor"
        s = s[:m.end()] + f'<div class="vqnav-bar">{block}</div>' + s[m.end():]
    i = s.lower().rfind("</head>")
    s = s[:i] + CSS + s[i:] if i >= 0 else CSS + s
    open(path, "w", encoding="utf-8").write(s)
    return "patched"


TARGETS = [
    # (file relative to ThePlace, repo, gallery back link or None, where)
    ("Ainulindale/image_gallery/Ainulindale_Gallery.html", "Ainulindale", None, "header_sp"),
    ("GenerationalLineage/image_gallery/Generational_Lineage_Gallery.html", "GenerationalLineage", None, "header_sp"),
    ("RiemannHypothesisProof/image_gallery/Riemann_Fermat_Atlas_Gallery.html", "RiemannHypothesisProof", None, "header_sp"),
    ("SedenionSpectralRelativity/image_gallery/Sedenion_Spectral_Relativity_Gallery.html", "SedenionSpectralRelativity", None, "header_sp"),
    ("SedenionSpectralRelativity/EquationSpace/gallery/equation_space_gallery.html", "SedenionSpectralRelativity", None, "after_h1"),
    ("VAPMIP/image_gallery/VAPMIP_Gallery.html", "VAPMIP", None, "header_sp"),
    ("VAPMIP/holcus_paths_gallery/Holcus_16D_Paths_Gallery.html", "VAPMIP", None, "header_sp"),
    ("BulletCluster/scaffolds/overlay_report.html", "BulletCluster", ("gallery.html", "Scaffold Gallery"), "bar"),
    ("BulletCluster/scaffolds/overlays/viewers/Pillars_shear.html", "BulletCluster", ("../../gallery.html", "Scaffold Gallery"), "after_h1"),
    ("BulletCluster/scaffolds/overlays/viewers/Crab_polarization.html", "BulletCluster", ("../../gallery.html", "Scaffold Gallery"), "after_h1"),
]
# the generator templates, so a regeneration keeps the block (their pages are written from these)
TEMPLATES = [("ContextPlease/claude/galleries/image_gallery_template.html", "%%REPO%%", "header_sp")]


def apply():
    for rel, repo, g, where in TARGETS:
        p = os.path.join(PLACE, rel)
        print(f"{patch(p, repo, g, where) if os.path.exists(p) else 'MISSING':<10} {rel}")


# ---------------------------------------------------------------------------------------------------------------------------- the check
SKIP = {".git", ".venv", "node_modules", "__pycache__", "site-packages", "_build", "_worktrees", "venv", "env", "lambeq_env", "archive", "zips-11-21-26", "x1_carbon_2026-11-28", ".claude"}
PAGE_DIRS = re.compile(r"(^|/)(gallery|image_gallery|visualizations|scaffolds|holcus_paths_gallery|EquationSpace/gallery)(/|$)")
ROOTS = {"ValaQuenta": PLACE + "/_worktrees/vq_phase/ValaQuenta"}


def pages():
    for repo in sorted(d for d in os.listdir(PLACE) if os.path.isdir(os.path.join(PLACE, d)) and not d.startswith((".", "_")) and d not in SKIP and d != "michaelrendier.github.io" and d != "ContextPlease"):
        root = ROOTS.get(repo, os.path.join(PLACE, repo))
        for d, dirs, files in os.walk(root):
            dirs[:] = [x for x in dirs if x not in SKIP]
            for f in files:
                p = os.path.join(d, f)
                rel = os.path.relpath(p, root).replace(os.sep, "/")
                if f.endswith(".html") and PAGE_DIRS.search(rel) and not re.search(r"template|_flow|/thumbs/", rel):
                    yield repo, p, rel


def chain(online=False):
    rows, bad = [], []
    site = os.path.join(PLACE, "michaelrendier.github.io", "gallery")
    for repo, p, rel in pages():
        s = open(p, encoding="utf-8", errors="ignore").read()
        if len(s) < 300 or "<html" not in s.lower():
            continue
        hrefs = [H.unescape(h) for h in re.findall(r'href="([^"#]+)', s)]
        is_idx = os.path.basename(p) == "index.html" or rel.count("/") == 1 or "gallery" in os.path.basename(p).lower()      # a gallery index or a standalone gallery page
        repo_ok = any(h.rstrip("/") == f"{SITE}gallery/{repo}.html" for h in hrefs) or (f"gallery/{repo}.html" in s and "michaelrendier.github.io" in s)
        list_ok = any(h.rstrip("/") == SITE.rstrip("/") for h in hrefs)
        back_ok = is_idx or any(not h.startswith(("http", "mailto", "data:", "#")) and os.path.exists(os.path.normpath(os.path.join(os.path.dirname(p), h.split("?")[0]))) and h.split("?")[0].endswith(".html") for h in hrefs)
        site_ok = os.path.exists(os.path.join(site, f"{repo}.html"))
        rows.append((repo, rel, back_ok, repo_ok, list_ok, site_ok))
        if not (back_ok and repo_ok and list_ok and site_ok):
            bad.append((repo, rel, back_ok, repo_ok, list_ok, site_ok))
    print(f"{len(rows)} gallery pages; chain complete on {len(rows) - len(bad)}; incomplete on {len(bad)}")
    for r in bad:
        print("  incomplete:", r[0], r[1], "back" if not r[2] else "", "repo-page-link" if not r[3] else "", "repo-list-link" if not r[4] else "", "no-local-repo-page" if not r[5] else "")
    # the repository pages themselves must lead back to the list and to their gallery
    miss = []
    for f in sorted(os.listdir(site)):
        s = open(os.path.join(site, f), encoding="utf-8", errors="ignore").read()
        if 'href="/"' not in s and f'href="{SITE}"' not in s:
            miss.append(f)
    print(f"repository pages: {len(os.listdir(site))}; without a link to the repository list: {len(miss)} {miss[:5]}")
    if online:
        urls = sorted({f"{SITE}gallery/{r[0]}.html" for r in rows} | {SITE})
        notok = []
        for u in urls:
            try:
                code = urllib.request.urlopen(urllib.request.Request(u, method="HEAD", headers={"User-Agent": UA}), timeout=20).status
            except Exception as e:
                code = getattr(e, "code", str(e)[:40])
            if code != 200:
                notok.append((u, code))
        print(f"online: {len(urls)} repository/list URLs checked; not 200: {notok}")
    return len(bad)


if __name__ == "__main__":
    if "--check" in sys.argv:
        sys.exit(1 if chain("--online" in sys.argv) else 0)
    apply()
