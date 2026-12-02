#!/usr/bin/env python3
"""audit_galleries.py (2026-12-02): READ-ONLY audit of every gallery page across the repositories under ThePlace.
For each page: (1) does it use the one standard style (the vq_lib/vq.css family, or carry the <!--vq-std--> marker); (2) does it have the navigation chain
visual -> its gallery index -> the repository page (https://michaelrendier.github.io/gallery/<Repo>.html) -> the repository list (https://michaelrendier.github.io/);
(3) do its relative links resolve on disk; (4) do the github.io links it uses answer 200 (HEAD, Mozilla user agent, public pages only).
ValaQuenta is read from the worktree on the phase_operator branch (origin/main plus the new engine), not from the stale main checkout.
usage: python3 audit_galleries.py [--online] [--json OUT.json]"""
import collections, json, os, re, sys, urllib.request, html as H
PLACE = os.path.expanduser("~/Projects/ThePlace")
UA = "Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0"
ROOTS = {"ValaQuenta": PLACE + "/_worktrees/vq_phase/ValaQuenta"}
SKIP = {".git", ".venv", "node_modules", "__pycache__", "site-packages", "_build", "_worktrees", "venv", "env", "lambeq_env", "archive", "zips-11-21-26", "x1_carbon_2026-11-28", ".claude"}
PAGE_DIRS = re.compile(r"(^|/)(gallery|image_gallery|visualizations|scaffolds|holcus_paths_gallery|EquationSpace/gallery|galleries)(/|$)")
SITE, CENTRAL = "https://michaelrendier.github.io/", "https://michaelrendier.github.io/"
repos = sorted(d for d in os.listdir(PLACE) if os.path.isdir(os.path.join(PLACE, d)) and not d.startswith((".", "_")) and d not in SKIP)
def walk(root):
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP]
        for f in files:
            if f.endswith(".html"): yield os.path.join(d, f)
rows = []
for repo in repos:
    root = ROOTS.get(repo, os.path.join(PLACE, repo))
    for p in walk(root):
        rel = os.path.relpath(p, root)
        if not PAGE_DIRS.search(rel.replace(os.sep, "/")): continue
        try: s = open(p, encoding="utf-8", errors="ignore").read()
        except OSError: continue
        if len(s) < 300 or "<html" not in s.lower(): continue
        hrefs = re.findall(r'href="([^"#]+)', s)
        rels = [h for h in hrefs if not re.match(r"(https?:|mailto:|data:|javascript:|//)", h)]
        broken = []
        for h in rels:
            tgt = os.path.normpath(os.path.join(os.path.dirname(p), H.unescape(h.split("?")[0])))
            if not os.path.exists(tgt): broken.append(h)
        std = ("vq.css" in s) or ("<!--vq-std-->" in s)
        repo_link = any((SITE + "gallery/" in h) and h.rstrip("/").endswith(".html") for h in hrefs)
        list_link = any(h.rstrip("/") == SITE.rstrip("/") or h.startswith(SITE + "index") for h in hrefs)
        is_index = os.path.basename(p) == "index.html"
        gal_back = is_index or any(os.path.basename(h.split("?")[0]) == "index.html" and not h.startswith("http") for h in hrefs)
        title = (re.search(r"<title>(.*?)</title>", s, re.S) or [None, ""])[1].strip()[:70]
        rows.append({"repo": repo, "path": rel, "index": is_index, "std": std, "gallery_back": gal_back, "repo_link": repo_link, "list_link": list_link, "broken": broken, "title": title,
                     "ext": sorted({h for h in hrefs if h.startswith(SITE)})})
print(f"{len(rows)} gallery pages in {len({r['repo'] for r in rows})} repositories")
by = collections.defaultdict(list)
for r in rows: by[(r["repo"], os.path.dirname(r["path"]).split("/")[0] if "/" in r["path"] else ".")].append(r)
print(f"{'repo / top folder':<46}{'pages':>6}{'std':>6}{'back':>6}{'repo':>6}{'list':>6}{'broken':>8}")
for k, v in sorted(by.items()):
    print(f"{k[0] + ' / ' + k[1]:<46}{len(v):>6}{sum(r['std'] for r in v):>6}{sum(r['gallery_back'] for r in v):>6}{sum(r['repo_link'] for r in v):>6}{sum(r['list_link'] for r in v):>6}{sum(bool(r['broken']) for r in v):>8}")
tot = lambda f: sum(1 for r in rows if f(r))
print(f"\nTOTAL: std style {tot(lambda r: r['std'])} / {len(rows)};  back to gallery {tot(lambda r: r['gallery_back'])};  link to repo page {tot(lambda r: r['repo_link'])};  link to repo list {tot(lambda r: r['list_link'])};  with a broken relative link {tot(lambda r: r['broken'])}")
if "--online" in sys.argv:
    urls = sorted({u for r in rows for u in r["ext"]} | {CENTRAL}); bad = []
    for u in urls:
        try:
            req = urllib.request.Request(u, method="HEAD", headers={"User-Agent": UA}); code = urllib.request.urlopen(req, timeout=20).status
        except Exception as e: code = getattr(e, "code", str(e)[:40])
        if code != 200: bad.append((u, code))
    print(f"\ngithub.io URLs used: {len(urls)}; not 200: {len(bad)}"); [print("  ", c, u) for u, c in bad]
if "--json" in sys.argv:
    json.dump(rows, open(sys.argv[sys.argv.index("--json") + 1], "w"), indent=1)
