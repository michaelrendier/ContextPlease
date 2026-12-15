#!/usr/bin/env python3
"""Refresh the generated table of Ainulindale wiki 155 from ValaQuenta/tools/falsifiability_table.py (run from ValaQuenta with its .venv)."""
import re, subprocess, sys
page = "/home/rendier/Projects/ThePlace/Ainulindale/wiki/155_falsifiability_sweep_valaquenta_and_udeo.md"
table = subprocess.run([".venv/bin/python", "tools/falsifiability_table.py"], capture_output=True, text=True, cwd="/home/rendier/Projects/ThePlace/ValaQuenta").stdout.strip()
s = open(page, encoding="utf-8").read()
i = s.index("| engine | grade |"); j = s.index("\n## 5.")
s = s[:i] + table + "\n" + s[j:]
open(page, "w", encoding="utf-8").write(s)
print("table rows:", table.count("\n"))
