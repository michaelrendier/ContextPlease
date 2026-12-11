#!/usr/bin/env python3
"""credscan.py -- MANDATORY credential scan before every push (Cody, 2026-12-10).

Why: GitGuardian caught two of Cody's old (dead) credentials in pushes. A dead credential is still
a leak of structure and habit, and a live one is a breach. Nothing leaves the machine unscanned.

What it scans: the lines ADDED by the commits that are about to be pushed (the outgoing range),
plus, with --tree, every tracked file in the working tree, plus, with --history, every commit
reachable from HEAD (slow; use it once per repo to find old leaks).

What it prints: file, line, rule name and a MASKED prefix (first 4 chars + length). It never prints
a whole secret. Exit status 1 = at least one hit = DO NOT PUSH.

Usage:
  credscan.py                      outgoing commits of the current repo (HEAD vs. its upstream / origin)
  credscan.py --tree               every tracked file now
  credscan.py --history            every commit reachable from HEAD
  credscan.py --repo PATH ...      run in another repo
  credscan.py --stdin-hook         called by the git pre-push hook (reads ref lines from stdin)
Install the hook with install_credscan_hook.sh (one global hooksPath, runs this on every push).

Rules are regexes for the well-known token shapes plus a generic assignment rule
(name contains token/secret/passw/api_key and the value is a long high-entropy string).
Failing rule matches stay in the output as data; there is no allowlist switch on purpose.
"""
import math, os, re, subprocess, sys

RULES = [
    ("github-classic-token",   re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}")),
    ("github-fine-grained",    re.compile(r"\bgithub_pat_[A-Za-z0-9_]{40,}")),
    ("anthropic-key",          re.compile(r"\bsk-ant-[A-Za-z0-9_\-]{20,}")),
    ("openai-style-key",       re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_\-]{32,}")),
    ("aws-access-key-id",      re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("google-api-key",         re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b")),
    ("slack-token",            re.compile(r"\bxox[abprs]-[A-Za-z0-9\-]{10,}")),
    ("private-key-block",      re.compile(r"-----BEGIN (?:RSA |EC |DSA |OPENSSH |PGP )?PRIVATE KEY")),
    ("stripe-live-key",        re.compile(r"\b[sr]k_live_[0-9A-Za-z]{20,}")),
    ("url-with-password",      re.compile(r"[a-z][a-z0-9+.\-]*://[^/\s:@]+:[^/\s:@]{4,}@[^/\s]+", re.I)),
]
GENERIC = re.compile(
    r"""(?ix)\b[\w.\-]*(?:token|secret|passw(?:or)?d|api[_\-]?key|auth[_\-]?key)[\w.\-]*\s*[:=]\s*
        ['"]?([A-Za-z0-9/+_\-=.]{20,})['"]?""")
SKIP_SUFFIX = (".png", ".jpg", ".jpeg", ".gif", ".pdf", ".zip", ".gz", ".bin", ".fits", ".ico",
               ".woff", ".woff2", ".ttf", ".mp3", ".mp4", ".ogg", ".wav", ".mid", ".npy", ".npz")


def entropy(s):
    if not s:
        return 0.0
    return -sum((s.count(c) / len(s)) * math.log2(s.count(c) / len(s)) for c in set(s))


def mask(s):
    return f"{s[:4]}…(len {len(s)})"


def scan_line(line):
    hits = []
    for name, rx in RULES:
        for m in rx.finditer(line):
            hits.append((name, mask(m.group(0))))
    for m in GENERIC.finditer(line):
        v = m.group(1)
        if entropy(v) >= 3.5 and not v.lower().startswith(("http", "your", "example", "xxxx")):
            hits.append(("generic-assignment", mask(v)))
    return hits


def git(repo, *a):
    return subprocess.run(["git", "-C", repo, *a], capture_output=True, text=True, errors="replace")


def scan_diff_text(text, label):
    """Scan unified-diff text; only '+' lines count. Returns hit list."""
    out, fname, ln = [], "?", 0
    for raw in text.splitlines():
        if raw.startswith("+++ "):
            fname = raw[6:] if raw.startswith("+++ b/") else raw[4:]
            continue
        if raw.startswith("@@"):
            mm = re.search(r"\+(\d+)", raw)
            ln = int(mm.group(1)) - 1 if mm else 0
            continue
        if raw.startswith("+") and not raw.startswith("+++"):
            ln += 1
            if fname.lower().endswith(SKIP_SUFFIX):
                continue
            for name, m in scan_line(raw[1:]):
                out.append((label, fname, ln, name, m))
        elif not raw.startswith("-"):
            ln += 1
    return out


def outgoing_range(repo, local="HEAD"):
    up = git(repo, "rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{u}")
    if up.returncode == 0:
        return f"{up.stdout.strip()}..{local}"
    # no upstream: everything not on any remote
    return f"{local}", ["--not", "--remotes"]


def scan_range(repo, rng, extra=()):
    r = git(repo, "log", "-p", "--no-color", "--format=commit %h", "-U0", rng, *extra)
    hits, label = [], "?"
    chunk = []
    for raw in r.stdout.splitlines():
        if raw.startswith("commit ") and len(raw) < 20:
            hits += scan_diff_text("\n".join(chunk), label)
            label, chunk = raw[7:], []
        else:
            chunk.append(raw)
    hits += scan_diff_text("\n".join(chunk), label)
    return hits


def scan_tree(repo):
    hits = []
    files = git(repo, "ls-files").stdout.splitlines()
    for f in files:
        if f.lower().endswith(SKIP_SUFFIX):
            continue
        p = os.path.join(repo, f)
        try:
            with open(p, "r", errors="replace") as fh:
                for i, line in enumerate(fh, 1):
                    for name, m in scan_line(line):
                        hits.append(("tree", f, i, name, m))
        except OSError:
            pass
    return hits


def report(repo, hits):
    name = os.path.basename(os.path.abspath(repo))
    if not hits:
        print(f"credscan: {name}: clean")
        return 0
    print(f"credscan: {name}: {len(hits)} HIT(S) -- DO NOT PUSH")
    for label, f, ln, rule, m in hits:
        print(f"  [{label}] {f}:{ln}  {rule}  {m}")
    print("  Remove the secret, rotate it if it was ever live, and do NOT rewrite history without Cody (NEVER rewrite history).")
    return 1


def main(argv):
    repo, mode, i = ".", "out", 0
    args = argv[1:]
    while i < len(args):
        a = args[i]
        if a == "--repo":
            repo = args[i + 1]; i += 1
        elif a in ("--tree", "--history", "--stdin-hook"):
            mode = a[2:]
        i += 1
    repo = git(repo, "rev-parse", "--show-toplevel").stdout.strip() or repo
    if mode == "tree":
        return report(repo, scan_tree(repo))
    if mode == "history":
        return report(repo, scan_range(repo, "HEAD"))
    if mode == "stdin-hook":
        hits = []
        for line in sys.stdin:
            parts = line.split()
            if len(parts) < 4:
                continue
            lref, lsha, rref, rsha = parts[:4]
            if set(lsha) == {"0"}:
                continue  # deleting a ref
            if set(rsha) == {"0"}:
                hits += scan_range(repo, lsha, ["--not", "--remotes"])
            else:
                hits += scan_range(repo, f"{rsha}..{lsha}")
        return report(repo, hits)
    rng = outgoing_range(repo)
    hits = scan_range(repo, rng[0], rng[1]) if isinstance(rng, tuple) else scan_range(repo, rng)
    return report(repo, hits)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
