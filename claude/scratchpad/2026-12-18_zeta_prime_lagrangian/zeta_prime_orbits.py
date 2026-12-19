#!/usr/bin/env python
# SPDX-License-Identifier: GPL-3.0-only
"""Rebuild S(t) = N(t) - theta/pi - 1 of the Riemann zeros from prime orbits only (PREREG.md beside this file, written first)."""
import json, math, sys, time
import numpy as np
from scipy.special import loggamma

ZF = "/home/rendier/Projects/ThePlace/RiemannHypothesisProof/data/zeros_25000_hp.tsv"
g = np.array([float(l.split("\t")[1]) for l in open(ZF).read().splitlines()[1:] if l.strip()])
assert len(g) == 25000 and g[0] > 14.13 and g[-1] > 21942
def theta(t): t = np.asarray(t, float); return np.imag(loggamma(0.25 + 0.5j*t)) - 0.5*t*math.log(math.pi)
import mpmath as mp
chk = max(abs(float(mp.siegeltheta(tv)) - float(theta(tv))) for tv in (14.5, 100.3, 5000.1, 21000.7))
print(f"theta check vs mpmath.siegeltheta, max |diff| = {chk:.2e}")
mid = 0.5*(g[:-1] + g[1:]); Nk = np.arange(1, len(g))               # N_zeros = k at midpoint k
S_all = Nk - theta(mid)/math.pi - 1
T = g[-1]; pred_sd = math.sqrt(math.log(math.log(T))/(2*math.pi**2))
P1 = dict(mean=float(S_all.mean()), sd=float(S_all.std()), predicted_sd_selberg=pred_sd, ratio=float(S_all.std()/pred_sd))
print("P1", P1)
idx = np.linspace(0, len(mid)-1, 1500).astype(int); t = mid[idx]; Sz = S_all[idx]
spacing = float(np.mean(np.diff(g)))

def primes_upto(n):
    s = np.ones(n+1, bool); s[:2] = False
    for i in range(2, int(n**0.5)+1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0]
def prime_powers(plist, lim):
    out = []                          # (ln n, m, n)
    for p in plist:
        m, n = 1, int(p)
        while n <= lim: out.append((math.log(p), m, n)); m += 1; n *= int(p)
    a = np.array(out, float); return a[:, 0], a[:, 1], a[:, 2]
def SP(t, lnp, m, n, x, kind, chunk=100):
    if kind == "selberg": w = np.where(n <= x, 1.0, np.where(n <= x*x, np.log(x*x/n)/math.log(x), 0.0))
    else:                 w = (n <= x*x).astype(float)
    keep = w > 0; lnp, m, n, w = lnp[keep], m[keep], n[keep], w[keep]; amp = w/(m*np.sqrt(n)); ph = lnp*m
    out = np.empty(len(t))
    for i in range(0, len(t), chunk): out[i:i+chunk] = -np.sin(np.outer(t[i:i+chunk], ph)) @ amp/math.pi
    return out
def R2r(a, b): return float(1 - np.sum((a-b)**2)/np.sum((a-a.mean())**2)), float(np.corrcoef(a, b)[0, 1])

XS = [10, 30, 100, 300, 1000, 3000]; LIM = max(XS)**2
t0 = time.time(); pl = primes_upto(LIM); lnp, m, n = prime_powers(pl, LIM); print(f"sieve to {LIM}: {len(pl)} primes, {len(n)} prime powers ({time.time()-t0:.1f}s)")
res = {"P1": P1, "theta_check": chk, "mean_zero_spacing": spacing, "n_sample": len(t), "real": {}, "cramer": {}, "lag": {}}
for kind in ("selberg", "sharp"):
    for x in XS:
        t0 = time.time(); R2, r = R2r(Sz, SP(t, lnp, m, n, x, kind)); res["real"][f"{kind}_{x}"] = dict(R2=R2, r=r)
        print(f"real {kind:8s} x={x:5d}  R2={R2:8.4f}  r={r:7.4f}  ({time.time()-t0:.1f}s)", flush=True)
# Cramer control: keep each integer n>=2 with probability 1/ln n, treat as 'primes' with the same prime-power structure; x up to 1000 (cost)
for seed in range(5):
    rng = np.random.default_rng(100+seed); nn = np.arange(2, 1001*1001); keepn = nn[rng.random(len(nn)) < 1/np.log(nn)]
    lc, mc, nc = prime_powers(keepn, 1000*1000)
    for x in (30, 100, 300, 1000):
        R2, r = R2r(Sz, SP(t, lc, mc, nc, x, "selberg")); res["cramer"][f"seed{seed}_{x}"] = dict(R2=R2, r=r)
    print("cramer seed", seed, {x: (round(res["cramer"][f"seed{seed}_{x}"]["R2"], 3), round(res["cramer"][f"seed{seed}_{x}"]["r"], 3)) for x in (30, 100, 300, 1000)}, flush=True)
# lag scan at x=1000 (shift the PRIME side in t)
for k in (-8, -4, -2, -1, -0.5, 0, 0.5, 1, 2, 4, 8):
    R2, r = R2r(Sz, SP(t + k*spacing, lnp, m, n, 1000, "selberg")); res["lag"][str(k)] = dict(R2=R2, r=r)
print("lag scan (units of mean spacing):", {k: round(v["r"], 3) for k, v in res["lag"].items()})
json.dump(res, open("results_2026-12-18.json", "w"), indent=1)
