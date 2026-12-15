#!/usr/bin/env python3
"""Sensitivity harness (read-only): for each public function of a module, call with defaults, then perturb each
numeric default and see whether the output changes. Output depends on input? JSON lines.
usage: sens.py MODULE_DOTTED_NAME"""
import sys, json, inspect, importlib, signal, math, hashlib, io, contextlib, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, "/home/rendier/Projects/ThePlace")

class TO(Exception): pass
def _alarm(*a): raise TO()
signal.signal(signal.SIGALRM, _alarm)

def canon(x, depth=0):
    try:
        import numpy as np
    except Exception:
        np = None
    if depth > 6: return "<deep>"
    if isinstance(x, float):
        return "nan" if x != x else repr(round(x, 9))
    if isinstance(x, (int, str, bool, type(None))): return repr(x)
    if np is not None and isinstance(x, np.generic): return canon(x.item(), depth)
    if np is not None and isinstance(x, np.ndarray): return "arr" + canon(x.round(9).tolist(), depth + 1)
    if isinstance(x, dict): return "{" + ",".join(f"{canon(k,depth+1)}:{canon(v,depth+1)}" for k, v in sorted(x.items(), key=lambda kv: repr(kv[0]))) + "}"
    if isinstance(x, (list, tuple, set, frozenset)):
        seq = sorted(x, key=repr) if isinstance(x, (set, frozenset)) else x
        return "[" + ",".join(canon(v, depth + 1) for v in seq) + "]"
    if isinstance(x, complex): return repr((round(x.real, 9), round(x.imag, 9)))
    return "<" + type(x).__name__ + ">"

def call(fn, kwargs, secs=8):
    signal.alarm(secs)
    try:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            r = fn(**kwargs)
        return ("ok", canon(r), r)
    except TO:
        return ("timeout", None, None)
    except BaseException as e:
        return ("err", type(e).__name__ + ":" + str(e)[:80], None)
    finally:
        signal.alarm(0)

VERD = {"ok", "verified", "holds", "passes", "passed", "match", "matches", "confirmed", "valid", "all_pass", "all_ok", "agree", "agrees", "consistent", "equal", "all_equal"}

def verdict_flags(r, path="", out=None, depth=0):
    out = [] if out is None else out
    if depth > 4: return out
    if isinstance(r, dict):
        for k, v in r.items():
            if isinstance(k, str) and (k in VERD or k.endswith("_ok") or k.startswith("is_") or k.endswith("_holds")) and isinstance(v, bool):
                out.append((path + "/" + k, v))
            verdict_flags(v, path + "/" + str(k), out, depth + 1)
    return out

def main(modname):
    try:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            m = importlib.import_module(modname)
    except BaseException as e:
        print(json.dumps(dict(mod=modname, fn="<import>", status="import-error", detail=str(e)[:120]))); return
    for name, fn in sorted(vars(m).items()):
        if name.startswith("_") or not inspect.isfunction(fn) or fn.__module__ != m.__name__: continue
        try: sig = inspect.signature(fn)
        except Exception: continue
        req = [p for p in sig.parameters.values() if p.default is p.empty and p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD, p.KEYWORD_ONLY)]
        rec = dict(mod=modname, fn=name, nparams=len(sig.parameters), required=[p.name for p in req])
        if req:
            rec["status"] = "needs-args"; print(json.dumps(rec)); continue
        st, c0, r0 = call(fn, {})
        rec["status"] = st
        if st != "ok":
            rec["detail"] = c0; print(json.dumps(rec)); continue
        rec["verdicts"] = verdict_flags(r0)
        ins, sens = [], []
        for p in sig.parameters.values():
            d = p.default
            if p.kind in (p.VAR_POSITIONAL, p.VAR_KEYWORD) or isinstance(d, bool): continue
            if isinstance(d, float) and math.isfinite(d):
                alts = [d * 1.37 + 0.011]
            elif isinstance(d, int):
                alts = [d + 1 if d < 1000 else d + 7]
            else: continue
            changed = False; errs = 0
            for a in alts:
                st2, c2, _ = call(fn, {p.name: a})
                if st2 == "ok" and c2 != c0: changed = True
                if st2 != "ok": errs += 1
            (sens if changed else ins).append(p.name if not errs else p.name + "(err)")
        rec["insensitive"] = ins; rec["sensitive"] = sens
        print(json.dumps(rec, default=str))

if __name__ == "__main__":
    main(sys.argv[1])
