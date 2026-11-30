#!/usr/bin/env python3
"""Measure real man pages: length, headings, how many sub-pages the family has, and how hard the opening reads (Flesch-Kincaid grade, a HEURISTIC: syllables are counted by vowel groups).

    python3 man_page_survey.py > man_page_survey.tsv        # run on any Linux machine with man-db; every number is computed from the pages installed there

Cody 2026-11-30: "documentation style writing ... in English a not so highly educated or in the field person can understand ... a good selection of the longest and most sub-man pages;
mount and all of its sub man pages are a good example."  Nothing is copied from the pages: this reads them and prints counts.
"""
import glob
import os
import re
import subprocess
import sys

# (section, name): the mount family (the anchor), the families with the most sub-pages, and the longest single pages on the machine this was written on (2026-11-30).
PAGES = [
    ("8", "mount"), ("8", "umount"), ("5", "fstab"), ("7", "mount_namespaces"), ("8", "mount.cifs"), ("8", "mount.fuse"), ("8", "mount.ntfs-3g"), ("1", "mountpoint"), ("8", "findmnt"), ("8", "losetup"),
    ("1", "git"), ("1", "git-config"), ("1", "git-rebase"), ("1", "git-log"), ("7", "gitrevisions"), ("7", "gittutorial"), ("7", "gitglossary"),
    ("1", "systemd"), ("5", "systemd.service"), ("5", "systemd.exec"), ("5", "systemd.unit"), ("5", "systemd.timer"), ("5", "systemd.resource-control"), ("1", "systemctl"),
    ("1ssl", "openssl"), ("1ssl", "openssl-req"), ("1ssl", "openssl-x509"),
    ("8", "apt-get"), ("5", "apt.conf"), ("1", "dpkg"),
    ("1", "bash"), ("1", "rsync"), ("1", "tar"), ("1", "curl"), ("1", "ssh"), ("5", "sshd_config"), ("1", "find"), ("5", "smb.conf"), ("5", "postconf"), ("1", "rclone"), ("1", "ffmpeg-all"),
]
ROOTS = ["/usr/share/man/man%s" % i for i in range(1, 9)]
HEAD = re.compile(r"^[A-Z][A-Z0-9 ,&/()-]{2,}$")


def render(section, name):
    env = dict(os.environ, MANWIDTH="80", MAN_KEEP_FORMATTING="", LC_ALL="C.UTF-8")
    r = subprocess.run(["man", section, name], capture_output=True, text=True, env=env, timeout=120)
    if r.returncode != 0 or not r.stdout.strip():
        return None
    return re.sub(r".\x08", "", r.stdout)                                  # strip backspace overstrike


def syllables(w):
    w = re.sub(r"[^a-z]", "", w.lower())
    if not w:
        return 0
    n = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and not w.endswith(("le", "ee")) and n > 1:
        n -= 1
    return max(n, 1)


def reading(text):
    sents = [s for s in re.split(r"(?<=[.!?])\s+", re.sub(r"\s+", " ", text)) if len(s.split()) >= 4]
    words = re.findall(r"[A-Za-z']+", " ".join(sents))
    if not sents or not words:
        return None
    syl = sum(syllables(w) for w in words)
    wps, spw = len(words) / len(sents), syl / len(words)
    return {"grade": round(0.39 * wps + 11.8 * spw - 15.59, 1), "words_per_sentence": round(wps, 1), "long_words_pct": round(100 * sum(1 for w in words if syllables(w) >= 3) / len(words), 1)}


def sections(text):
    out, cur = {}, None
    for line in text.splitlines():
        if HEAD.match(line.strip()) and not line.startswith(" "):
            cur = line.strip(); out[cur] = []
        elif cur:
            out[cur].append(line)
    return {k: "\n".join(v) for k, v in out.items()}


def family_size(name):
    base = re.split(r"[-._]", name)[0]
    files = set()
    for d in ROOTS:
        for f in glob.glob(os.path.join(d, base + "*")):
            stem = os.path.basename(f)
            stem = re.sub(r"\.[0-9][a-z]*(\.gz)?$", "", stem)
            if stem == base or re.match(re.escape(base) + r"[-._]", stem):
                files.add(stem)
    return len(files)


def main():
    print("\t".join(["page", "family", "family_pages", "lines", "words", "headings", "has_examples", "has_exit_status", "has_files", "has_environment", "has_bugs", "has_see_also",
                     "desc_grade", "desc_words_per_sentence", "desc_long_words_pct", "heading_names"]))
    for sec, name in PAGES:
        t = render(sec, name)
        if t is None:
            print(f"{name}({sec})\t-\t-\tNOT INSTALLED", file=sys.stderr); continue
        s = sections(t)
        keys = {k.upper(): k for k in s}
        desc = next((s[k] for u, k in keys.items() if u in ("DESCRIPTION", "INTRODUCTION", "OVERVIEW")), "")
        rd = reading(" ".join(desc.split()[:600])) or {}
        has = lambda *w: "yes" if any(any(x in u for x in w) for u in keys) else "no"
        print("\t".join(map(str, [f"{name}({sec})", re.split(r"[-._]", name)[0], family_size(name), len(t.splitlines()), len(t.split()), len(s),
                                  has("EXAMPLE"), has("EXIT STATUS", "RETURN VALUE", "DIAGNOSTICS"), has("FILES"), has("ENVIRONMENT"), has("BUGS"), has("SEE ALSO"),
                                  rd.get("grade", "-"), rd.get("words_per_sentence", "-"), rd.get("long_words_pct", "-"), "; ".join(list(s)[:14])])))


if __name__ == "__main__":
    main()
