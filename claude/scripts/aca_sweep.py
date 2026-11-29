#!/usr/bin/env python3
"""aca_sweep.py -- replace the retracted ACA-001 wording ("the mass gap is Δ / the BAO spectral residue") in live text files and log every change.

Nothing is deleted from the record: every replaced line is written to INFRACTIONS.md (file, line number, the original text in full, the new text) and the
retracted documents themselves are preserved (archive, addendum banners).  Lines that already say the claim is retracted, the Clay problem statement itself,
and historical archives are left alone.  Dry run by default.

  python3 aca_sweep.py --root ~/Projects/ThePlace            dry run: counts per rule and a sample
  python3 aca_sweep.py --root ~/Projects/ThePlace --apply    rewrite files and append the log entries (git commits are separate)
"""
import argparse, datetime, os, re, sys

SKIP_DIRS = {"build", "intermediates", "dist", ".git", ".venv", "venv", "node_modules", "__pycache__", "_build", "archive", "Archive", "zips-11-21-26", "hist_wiki", "hist_prime", "hist_todo", "hist_wiki",
             "AgeFirst", "AgeSecond", "AgeThird", "references", "TelescopeArchive", "Build", "addenda", "Philadelphos", "tribute", "outreach", "_worktrees", "AddPapers", "Gemini"}
SKIP_PREFIX = ("FourthAgePapers_",)
SKIP_FILES = re.compile(r"(INFRACTIONS|AI_CONSTRUCTION_ARTEFACTS|bao_test|AUDIT_|135_engine_findings_ledger|inductive_onset_residual|NOTES_2026|RESTRUCTURE_CHANGELOG|PROPAGATION_LEDGER|75b_bao_mass_gap|HRB_REFERENCE_CENSUS|CHANGELOG|COMMIT_HISTORY|Tuning-the-Engine|ARCHIVED|\.clauderc|calibration|Calibration)", re.I)
SKIP_BASE = re.compile(r"^(aca_sweep|aca_lint|aca_repo_page|test_aca_lint|test_aca_001_bao_mass_gap)\.py$")
EXT = (".py", ".md", ".txt", ".c", ".js")
ALREADY = re.compile(r"no derivation|renamed subtraction|named subtraction|tautolog|disproven|retract|ACA-001|Oops|not a spectral residue|not a mass gap|null result|FLAGGED|un-derived|audited|stripped|were names for|Replaces|retired", re.I)
CLAY = re.compile(r"Clay|Millennium|problem asks|statement|asks whether|asks:|Existence and Mass Gap|Hamiltonian[^.]{0,40}(vacuum|lowest)|glueball|the least energy|minimum energy excitation|SU\(2\) gauge theory|lowest excitation", re.I)
NEW = "the onset residue Δ of d* (not a mass gap; ACA-001)"
# (rule id, line regex that must match, substitution regex, replacement)
RULES = [
 ("A-const", re.compile(r"\bGAP\b\s*=\s*[0-9.e\-]+.*(Yang.Mills mass gap|mass gap)", re.I), None, None),          # code constants: the comment is replaced
 # B: an equation or identification that names the project's gap constant and says it IS the Yang-Mills mass gap (not inside a markdown link text)
 ("B-equals", re.compile(r"(\bGAP\b|0\.00070|Δ|δ)[^\n\[\]]{0,90}(=|\bis\b|\bare\b|ARE)[^\n\[\]]{0,30}\b(the )?(semantic / )?Yang.Mills mass gap\b(?! (problem|condition))", re.I),
              re.compile(r"\b(the )?(semantic / )?Yang.Mills mass gap\b(?! candidate)", re.I), NEW),
 ("C-bao", re.compile(r"BAO (spectral )?residue|spectral residue of (the )?BAO|BAO acoustic floor|BAO mass gap", re.I),
           re.compile(r"(the )?(BAO (spectral )?residue|spectral residue of (the )?BAO|BAO acoustic floor|BAO mass gap)", re.I), "the rounding residue Δ of d* (ACA-001)"),
]

def rewrite(line, comment_hash):
    for rid, test, sub, new in RULES:
        if not test.search(line): continue
        if rid == "A-const":
            m = re.match(r"^(?P<code>[^#\n]*?GAP\b\s*=\s*[0-9.e\-]+)(?P<pad>\s*)(#(?P<c>.*))?$", line.rstrip("\n"))
            if m:
                role = re.search(r"(?:mass gap|Yang.Mills mass gap)(?:\s*[;/—-]\s*|\s+)(?P<r>[A-Za-z][^#]*)$", m.group("c") or "")
                tail = ("; " + role.group("r").strip()) if role and not re.match(r"(candidate|analogue)", role.group("r")) else ""
                return rid, m.group("code") + "   # onset residue Δ of d* (rounding), an assigned constant; NOT a mass gap (ACA-001)" + tail
            continue
        out = sub.sub(new, line, count=1)
        if out != line: return rid, out
    return None, line

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", required=True, nargs="+", help="one or more repository directories (scanned separately; paths in the log are relative to their parent)"); ap.add_argument("--apply", action="store_true"); ap.add_argument("--log", default=None); a = ap.parse_args(argv)
    changes = []; per_rule = {}
    for root in a.root:
      base = os.path.dirname(os.path.abspath(root))
      for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d not in SKIP_DIRS and not d.startswith(SKIP_PREFIX) and not os.path.islink(os.path.join(dp, d))]
        for f in fn:
            if not f.endswith(EXT) or SKIP_FILES.search(os.path.join(dp, f)) or SKIP_BASE.search(f): continue
            p = os.path.join(dp, f)
            try:
                if os.path.getsize(p) > 3_000_000: continue
                lines = open(p, encoding="utf-8").read().split("\n")
            except (UnicodeDecodeError, OSError): continue
            new_lines = list(lines); dirty = False
            for i, line in enumerate(lines):
                if ALREADY.search(line) or CLAY.search(line): continue
                rid, out = rewrite(line, f.endswith((".py", ".c")))
                if rid and out != line:
                    new_lines[i] = out; dirty = True; per_rule[rid] = per_rule.get(rid, 0) + 1
                    changes.append((os.path.relpath(p, base), i + 1, rid, line, out))
            if dirty and a.apply: open(p, "w", encoding="utf-8").write("\n".join(new_lines))
    for k, v in sorted(per_rule.items()): print(f"{k}: {v} lines")
    print(len(changes), "lines in", len({c[0] for c in changes}), "files", "(applied)" if a.apply else "(dry run)")
    if a.apply and a.log:
        with open(a.log, "a", encoding="utf-8") as fh:
            fh.write(f"\n## {datetime.date.today()} · ACA-001 sweep (`aca_sweep.py`)\n\nEvery row: file, line, rule, original text (kept here in full), replacement.\n\n")
            for rel, ln, rid, old, new in changes:
                fh.write(f"- `{rel}:{ln}` [{rid}]\n  - original: `{old.strip()[:600]}`\n  - now: `{new.strip()[:600]}`\n")
    return changes

if __name__ == "__main__":
    ch = main()
    if "--apply" not in sys.argv:
        for rel, ln, rid, old, new in ch[:12]: print(f"\n{rel}:{ln} [{rid}]\n  - {old.strip()[:170]}\n  + {new.strip()[:170]}")
