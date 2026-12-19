#!/usr/bin/env python
# SPDX-License-Identifier: GPL-3.0-only
"""Primon gas test (PREREG.md beside this file, written first)."""
import sys, math, json
import numpy as np, sympy as sp, mpmath as mp
sys.path.insert(0, "/home/rendier/Projects/ThePlace")
mp.mp.dps = 30
OUT = {}
def rec(k, **kw): OUT[k] = kw; print(f"[{k}] " + "; ".join(f"{a}={b}" for a, b in kw.items()), flush=True)

# --- Hamiltonian step (as wiki 160)
q, v, p_, w = sp.symbols("q v p w", positive=True)
L = v**2/2 - w**2*q**2/2; Hs = sp.hessian(L, (v,)); H = sp.simplify(p_*v - L).subs(v, p_)
rec("H_p", velocity_Hessian_rank=Hs.rank(), H=str(sp.simplify(p_**2/2 + w**2*q**2/2)), L=str(L))
# spectrum / Z of one oscillator, zero-point dropped (INPUT): sum_n e^{-beta w n} = 1/(1-p^-beta); geometric series, so this line is an identity, not a test
pp = 3; beta = 1.5; z_num = sum(math.exp(-beta*math.log(pp)*n) for n in range(0, 400)); rec("one_oscillator_Z_identity", p=pp, beta=beta, sum_n=z_num, closed=1/(1-pp**-beta))

def sieve(n):
    s = np.ones(n+1, bool); s[:2] = False
    for i in range(2, int(n**0.5)+1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0]
PR = sieve(10**7); LN = np.log(PR.astype(float)); rec("sieve", primes=len(PR))
def logZ(beta, lnp=LN, cuts=(10**7,)):
    s = np.cumsum(-np.log(1 - np.exp(-beta*lnp))); out = {}
    for c in cuts: out[c] = s[np.searchsorted(PR, c, side="right")-1]
    return out
def U(beta, lnp=LN):
    return float(np.sum(lnp/(np.exp(beta*lnp) - 1)))

# --- Q1 / Q2: real beta
res = {}
for b in (2.0, 1.5, 1.1, 1.01):
    z = mp.zeta(b); lz = float(mp.log(z)); lzP = float(logZ(b)[10**7].real); err = abs(lzP - lz); pred = 1e7**(1-b)/((b-1)*math.log(1e7))
    res[b] = dict(lnzeta=lz, lnZ_P=lzP, abs_err=err, predicted_tail=pred, ratio=err/pred)
    rec(f"Q1_beta{b}", **res[b])
for b in (2.0, 1.5):
    Uz = float(-mp.zeta(b, derivative=1)/mp.zeta(b)); UP = U(b); rec(f"Q2_beta{b}", U_zeta=Uz, U_gas=UP, abs_diff=abs(Uz-UP), tail_estimate=1e7**(1-b)/(b-1))
# --- Q3: jitter null
errs = []
for seed in range(8):
    u = np.random.default_rng(300+seed).uniform(-0.05, 0.05, len(PR)); lz = float(mp.log(mp.zeta(2.0)))
    errs.append(abs(float(logZ(2.0, LN+u)[10**7].real) - lz))
rec("Q3_jitter_beta2", real_err=res[2.0]["abs_err"], jitter_errs_min=min(errs), jitter_errs_max=max(errs), factor_worse_min=min(errs)/max(res[2.0]["abs_err"], 1e-300))

# --- Q4 / Q5: critical line
zf = "/home/rendier/Projects/ThePlace/RiemannHypothesisProof/data/zeros_25000_hp.tsv"
gam = np.array([float(l.split("\t")[1]) for l in open(zf).read().splitlines()[1:21+1] if l.strip()])
mid = 0.5*(gam[:-1] + gam[1:])[:20]; CUTS = (10**2, 10**3, 10**4, 10**5, 10**6, 10**7)
at_zero = {c: [] for c in CUTS}; ratio = {c: [] for c in CUTS}
for g_ in gam[:20]:
    s = 0.5 + 1j*g_; ls = np.cumsum(-np.log(1 - np.exp(-s*LN)))
    for c in CUTS: at_zero[c].append(abs(np.exp(ls[np.searchsorted(PR, c, side="right")-1])))
zeta_at_zero = [abs(complex(mp.zeta(mp.mpc(0.5, float(g_))))) for g_ in gam[:20]]
rec("Q4_zeta_at_zero", max_abs_zeta=max(zeta_at_zero), note="mpmath at the 32-digit gamma, float cast; exact value ~0")
for c in CUTS: rec(f"Q4_P{c}", median_abs_Z=float(np.median(at_zero[c])), min=float(np.min(at_zero[c])), max=float(np.max(at_zero[c])))
for tm in mid:
    s = 0.5 + 1j*tm; ls = np.cumsum(-np.log(1 - np.exp(-s*LN))); zt = complex(mp.zeta(mp.mpc(0.5, float(tm))))
    for c in CUTS: ratio[c].append(abs(np.exp(ls[np.searchsorted(PR, c, side="right")-1])/zt - 1))
for c in CUTS: rec(f"Q5_P{c}", median_abs_ratio_minus_1=float(np.median(ratio[c])), max=float(np.max(ratio[c])))
# --- Q6 tautology flag
from ValaQuenta.engines.operators.h_rb_hat import maths as RB
rec("Q6_identity_flag", maxdiff=max(abs(RB.geometric_coupling(int(pp_), 0.5) - math.exp(-0.5*math.log(pp_))) for pp_ in RB.PRIMES[:20]), TAUTOLOGY="p^-sigma = exp(-sigma ln p) by algebra")
json.dump(OUT, open("results_2026-12-18.json", "w"), indent=1, default=str)
