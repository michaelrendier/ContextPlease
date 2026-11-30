#!/usr/bin/env python3
"""Copy prose documents (pdf, txt, md, rtf, docx, odt, epub) found under /home/rendier into /home/rendier/Documents/MirrorDirectory/, skipping anything already in Documents
(by content hash), software trees, caches and hidden folders. Anything that looks financial, legal, medical-personal or secret-bearing is NOT copied: it is listed in REVIEW_NOT_COPIED.tsv
for the owner to decide. Writes MANIFEST.tsv (copied), SKIPPED_DUPLICATES.tsv and REVIEW_NOT_COPIED.tsv into MirrorDirectory/_MANIFEST/.
    python3 mirror_documents.py            # dry run: counts only
    python3 mirror_documents.py --copy     # copy
"""
import hashlib, os, re, shutil, subprocess, sys, collections

HOME = "/home/rendier"
DEST = os.path.join(HOME, "Documents", "MirrorDirectory")
DOCS = os.path.join(HOME, "Documents")
EXT = {".pdf", ".txt", ".md", ".rtf", ".docx", ".odt", ".epub"}
EXCLUDE_TOP = {"Projects", "nltk_data", "miniforge3", "nlp_data", "Programs", "Games", "flutter", "Android", "venvs", "Documents", "Templates", "Public",
               "Handover_X1_2026-11-28", "restore-kit-2026-08-19", "snap", "bin", "lib", "go", "node_modules", "PlayOnLinux's virtual drives", "PlayOnLinux"}
PRUNE_NAMES = {"node_modules", "site-packages", "__pycache__", ".git", "build", "CMakeFiles", "dist", "venv", ".venv", "target", "vendor"}
PROJECT_MARKERS = {".git", "CMakeLists.txt", "package.json", "pyproject.toml", "setup.py", "Makefile", "Cargo.toml", "pubspec.yaml", "go.mod", "meson.build"}
BORING = re.compile(r"^(readme|license|licence|copying|copyright|changelog|changes|contributing|authors|notice|install|requirements|cmakecache|cmakelists|link|install_manifest|"
                    r"pull_request_template|issue_template|credits|todo|manifest|version|history|news|thanks|code_of_conduct)", re.I)
SENS_NAME = re.compile(r"(social[-_ ]?security|benefit|statement|tax|1099|w-?2\b|invoice|receipt|bank|payroll|paystub|password|passwd|credential|secret|token|api[-_ ]?key|private|"
                       r"\bssn\b|passport|insurance|lawsuit|attempted|murder|police|court|subpoena|divorce|custody|medical[-_ ]?record|lab[-_ ]?result|prescription|"
                       r"mortgage|loan|credit[-_ ]?report|resume|vaccin|orcid|authentication|backup|auth[-_ ]codes|2fa|recovery|email|e-mail|mailing|contact|conversation|read_before_sending|datasheet|data[-_ ]sheet)", re.I)
SENS_DIR = re.compile(r"(business|bank|tax|fund[ _-]?raiser|legal|court|medical|insurance|payroll|finance|accounting|clothing|brandon brown|tribal)", re.I)
SENS_CONTENT = re.compile(r"(ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-ant-[A-Za-z0-9_-]{20,}|sk-[A-Za-z0-9]{32,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----|"
                          r"(?i:password\s*[:=]\s*\S+)|(?i:bearer\s+[A-Za-z0-9._-]{30,})|\b\d{3}-\d{2}-\d{4}\b|(?i:social security (number|statement))|(?i:routing number)|(?i:account number)|"
                          r"(?i:date of birth)|(?i:driver'?s? licen[sc]e number))")


def sha(path, block=1 << 20):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        while True:
            b = fh.read(block)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def project_root(d):
    try:
        return any(m in os.listdir(d) for m in PROJECT_MARKERS)
    except OSError:
        return False


def content_flag(path, ext):
    try:
        if ext == ".pdf":
            out = subprocess.run(["pdftotext", "-l", "3", path, "-"], capture_output=True, timeout=20).stdout.decode("utf-8", "ignore")
        elif ext in (".txt", ".md", ".rtf"):
            out = open(path, "rb").read(300000).decode("utf-8", "ignore")
        else:
            return None
        m = SENS_CONTENT.search(out)
        return m.group(0)[:40] if m else None
    except Exception:
        return None


def main(copy):
    have = {}
    print("hashing Documents ...", flush=True)
    for d, dirs, files in os.walk(DOCS):
        if os.path.abspath(d).startswith(DEST):
            dirs[:] = []
            continue
        for f in files:
            try:
                have[sha(os.path.join(d, f))] = os.path.join(d, f)
            except OSError:
                pass
    print(len(have), "files already in Documents", flush=True)
    cands, review, dup = [], [], []
    seen = dict(have)
    stats = collections.Counter()
    for top in sorted(os.listdir(HOME)):
        if top.startswith(".") or top in EXCLUDE_TOP:
            continue
        p = os.path.join(HOME, top)
        walk = [(HOME, [], [top])] if os.path.isfile(p) else os.walk(p)
        if os.path.isfile(p):
            walk = [(HOME, [], [top])]
        for d, dirs, files in walk:
            dirs[:] = [x for x in dirs if not x.startswith(".") and x not in PRUNE_NAMES and not project_root(os.path.join(d, x))]
            if d != HOME and project_root(d):
                dirs[:] = []
                continue
            for f in files:
                ext = os.path.splitext(f)[1].lower()
                path = os.path.join(d, f)
                if ext not in EXT or f.startswith(".") or BORING.match(f):
                    continue
                if "thesearecool" in d and ext != ".pdf":
                    stats["tools-text-skipped"] += 1
                    continue
                try:
                    size = os.path.getsize(path)
                except OSError:
                    continue
                if (ext in (".txt", ".md", ".rtf") and size < 2048) or (ext not in (".txt", ".md", ".rtf") and size < 20480) or size > 400 * 1024 * 1024:
                    stats["size-skipped"] += 1
                    continue
                rel = os.path.relpath(path, HOME)
                reason = None
                if SENS_NAME.search(f):
                    reason = "name: " + SENS_NAME.search(f).group(0)
                elif SENS_DIR.search(os.path.dirname(rel)):
                    reason = "folder: " + SENS_DIR.search(os.path.dirname(rel)).group(0)
                if reason:
                    review.append((path, size, reason)); stats["review"] += 1
                    continue
                flag = content_flag(path, ext)
                if flag:
                    review.append((path, size, "content: " + flag)); stats["review"] += 1
                    continue
                try:
                    h = sha(path)
                except OSError:
                    continue
                if h in seen:
                    dup.append((path, size, seen[h])); stats["duplicate"] += 1
                    continue
                seen[h] = path
                cands.append((path, rel, size, h)); stats["copy"] += 1
    tot = sum(c[2] for c in cands)
    print(dict(stats), "to copy: %d files, %.2f GB" % (len(cands), tot / 1e9))
    by = collections.Counter(); sz = collections.Counter()
    for p, rel, s_, h in cands:
        k = "/".join(rel.split("/")[:2]); by[k] += 1; sz[k] += s_
    for k, v in by.most_common(15):
        print("  %5d  %6.2f GB  %s" % (v, sz[k] / 1e9, k))
    if not copy:
        return
    os.makedirs(os.path.join(DEST, "_MANIFEST"), exist_ok=True)
    with open(os.path.join(DEST, "_MANIFEST", "MANIFEST.tsv"), "w") as m:
        m.write("source\tdestination\tbytes\tsha256\n")
        for p, rel, s_, h in cands:
            dst = os.path.join(DEST, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            if not os.path.exists(dst):
                shutil.copy2(p, dst)
            m.write(f"{p}\t{dst}\t{s_}\t{h}\n")
    with open(os.path.join(DEST, "_MANIFEST", "SKIPPED_DUPLICATES.tsv"), "w") as m:
        m.write("source\tbytes\talready_at\n")
        for p, s_, o in dup:
            m.write(f"{p}\t{s_}\t{o}\n")
    with open(os.path.join(DEST, "_MANIFEST", "REVIEW_NOT_COPIED.tsv"), "w") as m:
        m.write("source\tbytes\treason\n")
        for p, s_, r in review:
            m.write(f"{p}\t{s_}\t{r}\n")
    print("copied", len(cands), "files to", DEST)


if __name__ == "__main__":
    main("--copy" in sys.argv)
