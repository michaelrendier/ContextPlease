#!/usr/bin/env python3
"""aca_lint.py -- mechanical part of Prime Directive #5 (No target in the inputs); see ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md.

Flags, in .py / .md / .txt files (never inside archive/ directories, INFRACTIONS.md, the master document, or lines that carry an ACA-/Oops:/retraction marker):
  L1  a number "from memory" / "recalled" / "from my memory"                      (T7)
  L2  a literal success flag in a result:  'zero_free_params': True, 'verified': True, ...   (T4)
  L3  claim phrases without a test id on the same line: "zero free parameters", "derived without fitting", "strongest form of evidence",
      "self-organises/self-organise", "Fight me"                                       (T9)
  L4  python `assert x == x` / a comparison whose two sides are the same expression  (T2, minimal form)
It cannot judge whether a result is a finding; it catches the written signatures of the failure types so they are noticed at commit time.

  python3 aca_lint.py PATH [PATH ...]                 scan paths (files or directories); exit 1 if any finding is not in the baseline
  python3 aca_lint.py --diff [REV] [--repo DIR]       scan only lines added since REV (default HEAD) in a git repository (pre-commit use)
  python3 aca_lint.py PATH --write-baseline FILE      record the current findings as the accepted baseline (existing text gradually cleaned, new text held to the rule)
  python3 aca_lint.py PATH --baseline FILE            report only findings not in the baseline
"""
import argparse, ast, json, os, re, subprocess, sys

SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__", "_build", "archive", "zips-11-21-26", "hist_wiki", "hist_prime", "hist_todo"}
SKIP_FILES = {"INFRACTIONS.md", "AI_CONSTRUCTION_ARTEFACTS.md", "aca_lint.py", "test_aca_lint.py"}
EXT = (".py", ".md", ".txt")
MARK = re.compile(r"ACA-\d+|Oops:|retract|RETRACT|FAILS|infraction|test_\w+|X-\d+", re.I)
RULES = [
    ("L1", re.compile(r"from (my )?memory|\brecalled\b", re.I), "a number from memory: read it from the source (Literature Download Protocol)"),
    ("L2", re.compile(r"""['"](zero_free_params|verified|all_pass|confirmed|derived)['"]\s*:\s*True"""), "a literal success flag: compute it"),
    ("L3", re.compile(r"zero[- ]free[- ]param|derived without fitting|strongest form of evidence|self-organis(es|e)\b|\bFight me\b", re.I), "a claim phrase with no test id on the line"),
]

def lint_text(path, text, only_lines=None):
    out = []
    for i, line in enumerate(text.splitlines(), 1):
        if only_lines is not None and i not in only_lines: continue
        if MARK.search(line): continue
        for rid, rx, msg in RULES:
            if rx.search(line): out.append({"file": path, "line": i, "rule": rid, "text": line.strip()[:160], "why": msg})
    if path.endswith(".py"):
        try: tree = ast.parse(text)
        except SyntaxError: tree = None
        for n in ast.walk(tree) if tree else []:
            if isinstance(n, ast.Compare) and len(n.ops) == 1 and isinstance(n.ops[0], (ast.Eq, ast.Is)) and ast.dump(n.left) == ast.dump(n.comparators[0]):
                if only_lines is None or n.lineno in only_lines:
                    out.append({"file": path, "line": n.lineno, "rule": "L4", "text": text.splitlines()[n.lineno - 1].strip()[:160], "why": "both sides of the comparison are the same expression"})
    return out

def walk(paths):
    for p in paths:
        if os.path.isfile(p): yield p; continue
        for dp, dn, fn in os.walk(p):
            dn[:] = [d for d in dn if d not in SKIP_DIRS]
            for f in fn:
                if f.endswith(EXT) and f not in SKIP_FILES: yield os.path.join(dp, f)

def diff_lines(repo, rev):
    """{file: set(added line numbers)} from `git diff -U0 REV` (plus staged)."""
    res = {}
    d = subprocess.run(["git", "-C", repo, "diff", "-U0", rev], capture_output=True, text=True).stdout
    cur = None
    for l in d.splitlines():
        if l.startswith("+++ b/"): cur = l[6:]; res.setdefault(cur, set())
        elif l.startswith("@@") and cur:
            m = re.search(r"\+(\d+)(?:,(\d+))?", l); a = int(m.group(1)); n = int(m.group(2) or 1); res[cur].update(range(a, a + n))
    return res

def key(f): return f"{f['file']}|{f['rule']}|{f['text']}"

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="*"); ap.add_argument("--diff", nargs="?", const="HEAD"); ap.add_argument("--repo", default=".")
    ap.add_argument("--baseline"); ap.add_argument("--write-baseline"); a = ap.parse_args(argv)
    found = []
    if a.diff is not None:
        for f, lines in diff_lines(a.repo, a.diff).items():
            p = os.path.join(a.repo, f)
            if f.endswith(EXT) and os.path.basename(f) not in SKIP_FILES and not any(s in f.split("/") for s in SKIP_DIRS) and os.path.isfile(p):
                found += lint_text(f, open(p, encoding="utf-8", errors="ignore").read(), lines)
    else:
        for p in walk(a.paths or ["."]): found += lint_text(p, open(p, encoding="utf-8", errors="ignore").read())
    if a.write_baseline:
        json.dump(sorted(key(f) for f in found), open(a.write_baseline, "w"), indent=0); print(f"baseline of {len(found)} findings written to {a.write_baseline}"); return 0
    if a.baseline and os.path.exists(a.baseline):
        base = set(json.load(open(a.baseline))); found = [f for f in found if key(f) not in base]
    for f in found: print(f"{f['file']}:{f['line']}: {f['rule']} {f['why']}\n    {f['text']}")
    print(f"{len(found)} finding(s)"); return 1 if found else 0

if __name__ == "__main__":
    sys.exit(main())
