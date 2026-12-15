#!/usr/bin/env python3
"""aca_edit.py -- replace a live statement by hand (rule H) and log it in INFRACTIONS.md exactly as aca_sweep.py does: file, line, original in full, replacement.

Library use:   from aca_edit import Editor
               ed = Editor("ACA-022"); ed.replace(path, old, new)  (old must occur exactly once)  ...  ed.write_log()
Nothing is deleted from the record: the original text goes to INFRACTIONS.md under "ACA-NNN hand edits (rule H)".
"""
import datetime, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
INF = os.path.normpath(os.path.join(HERE, "..", "..", "INFRACTIONS.md"))
ROOT = os.path.expanduser("~/Projects/ThePlace")

class Editor:
    def __init__(self, aca):
        self.aca, self.rows = aca, []
    def replace(self, path, old, new, rule="H"):
        s = open(path, encoding="utf-8").read()
        n = s.count(old)
        if n != 1:
            raise ValueError(f"{path}: expected exactly one occurrence, found {n}: {old[:60]!r}")
        line = s[:s.index(old)].count("\n") + 1
        open(path, "w", encoding="utf-8").write(s.replace(old, new))
        self.rows.append((os.path.relpath(path, ROOT), line, rule, old, new))
    def replace_all(self, path, old, new, rule="H"):
        """Replace every occurrence, logging each line (the same file may carry the statement more than once)."""
        s = open(path, encoding="utf-8").read()
        if old not in s:
            return 0
        n = 0
        pos = 0
        while True:
            i = s.find(old, pos)
            if i < 0: break
            line = s[:i].count("\n") + 1
            self.rows.append((os.path.relpath(path, ROOT), line, rule, old, new)); n += 1; pos = i + len(old)
        open(path, "w", encoding="utf-8").write(s.replace(old, new))
        return n
    def write_log(self):
        if not self.rows: return
        d = datetime.date.today().isoformat()
        with open(INF, "a", encoding="utf-8") as fh:
            fh.write(f"\n## {d} · {self.aca} hand edits (rule H)\n\nEvery row: file, line, rule, original text (kept here in full), replacement.\n\n")
            for f, ln, rule, old, new in self.rows:
                o = old.replace("\n", "\\n"); n = new.replace("\n", "\\n")
                fh.write(f"- `{f}:{ln}` [{rule}]\n  - original: `{o}`\n  - now: `{n}`\n")
        self.rows = []
