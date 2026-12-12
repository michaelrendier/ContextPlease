#!/usr/bin/env python3
"""Verify CrabNebula on the SDCard against the recorded size and sha256 of every file in the state*.json files (read-only)."""
import glob, hashlib, json, os, sys
OLD = "/media/rendier/Telescope Data/CrabNebula/"; ROOT = "/media/rendier/SDCard/inbox/CrabNebula/"
rec = {}
for f in sorted(glob.glob(ROOT + "state*.json")):
    for p, v in json.load(open(f)).items():
        rec[p.replace(OLD, ROOT)] = v
bad = []; n = 0
for p, v in sorted(rec.items()):
    n += 1
    if not os.path.exists(p): bad.append(("MISSING", p)); print("MISSING", p, flush=True); continue
    sz = os.path.getsize(p)
    if sz != v.get("bytes"): bad.append(("SIZE", p)); print("SIZE", p, sz, v.get("bytes"), flush=True); continue
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for b in iter(lambda: fh.read(8 << 20), b""): h.update(b)
    if h.hexdigest() != v.get("sha256"): bad.append(("SHA", p)); print("SHA MISMATCH", p, flush=True)
    else: print("ok", os.path.basename(p), sz, flush=True)
on_disk = {os.path.join(d, f) for d, _, fs in os.walk(ROOT + "data") for f in fs}
extra = sorted(on_disk - set(rec))
print("EXTRA not in any state file:", len(extra)); [print("  ", e) for e in extra[:20]]
print("DONE", n, "recorded;", len(bad), "problems")
