#!/usr/bin/env python3
"""qgp_and_scan.py (2026-11-28). Part A: could a perturbation in the quark-gluon plasma be causally connected to BAO-scale modes?  (horizon arithmetic)
Part B: do the dimensionless numbers of the BAO residue coincide with d*, Delta or A_PI?  The candidate list and the +-1 % window are fixed BEFORE the comparison.
Inputs for A (standard, cited as such): QCD crossover T_c ~ 155 MeV (lattice QCD, HotQCD and Wuppertal-Budapest agree within errors; value recalled, order of magnitude is all that is used),
g* ~ 61.75 just above T_c (Standard Model counting), Planck mass 1.2209e19 GeV, T0 = 2.7255 K, g*s0 = 3.91."""
import math, json, sys
sys.path.insert(0, '/home/rendier/Projects/ThePlace/.claude/scratchpad/2026-11-28_bao_residue')
import bao_residue as B
import numpy as np
from scipy import optimize
Mpl = 1.2209e19; GeV_inv_m = 1.97327e-16; Mpc = 3.08568e22
eV_per_K = 8.617333e-5
T0_GeV = B.Tcmb * eV_per_K * 1e-9
res = {}
for Tc_MeV in (140.0, 155.0, 170.0, 300.0):
    T = Tc_MeV * 1e-3; gs = 61.75
    a = (3.91 / gs) ** (1 / 3) * T0_GeV / T
    Hh = 1.66 * math.sqrt(gs) * T * T / Mpl                       # GeV
    Rh_phys_m = (1.0 / Hh) * GeV_inv_m                             # Hubble radius, metres
    k_H = a * Hh * GeV_inv_m ** -1 * Mpc ** -1 * 1.0               # a H in 1/Mpc comoving: a * H[GeV] / (hbar c [GeV m]) * Mpc ...
    # a H /c  in 1/m  = a * Hh / GeV_inv_m ... (H in GeV -> 1/m: divide by hbar c = 1.97327e-16 GeV m)
    kH_per_m = a * Hh / GeV_inv_m; kH_per_Mpc = kH_per_m * Mpc
    res[f"T_c={Tc_MeV} MeV"] = {"a": a, "hubble_radius_physical_m": Rh_phys_m, "comoving_hubble_radius_Mpc": 1.0 / kH_per_Mpc, "k_H_per_Mpc": kH_per_Mpc,
                               "ratio_k_H_to_k_BAO": kH_per_Mpc / (2 * math.pi / 150.0)}
# horizon entry of the BAO mode: a H(a) = k
Om_h2 = B.Om_h2; h = B.h; Or = B.Or_h2 / h ** 2; Om = Om_h2 / h ** 2; OL = 1 - Om - Or
H0 = B.H0 / 299792.458                                           # 1/Mpc
aH = lambda z: (1.0 / (1 + z)) * H0 * math.sqrt(Om * (1 + z) ** 3 + Or * (1 + z) ** 4 + OL)
kbao = 2 * math.pi / 147.05
z_enter = optimize.brentq(lambda z: aH(z) - kbao, 1e2, 1e8)
res["BAO mode k=2pi/147 Mpc enters the horizon at z"] = z_enter
res["...which is T (eV)"] = B.Tcmb * eV_per_K * (1 + z_enter)
res["...times (in years) after the big bang, radiation era t ~ 2.4 s/sqrt(g*) (T/MeV)^-2 -> years"] = 2.42 / math.sqrt(3.36) * (res["...which is T (eV)"] * 1e-6) ** -2 / 3.156e7
# Part B: candidate dimensionless numbers of the BAO residue, fixed before comparing
s = 147.049; d = B.run()
cand = {
  "W_first_peak": d["wiggle_amplitude_first_peak"],
  "s H0 / c": s * B.H0 / 299792.458,
  "k_eq s": B.k_eq * s,
  "k_Silk s": B.k_silk * s,
  "R_drag (baryon loading)": B.R_d,
  "c_s(drag)/c": 1 / math.sqrt(3 * (1 + B.R_d)),
  "z_eq / z_drag": B.z_eq / 1059.94,
  "Omega_b/Omega_m": B.fb,
  "xi-bump fraction": d["bump_fraction_of_xi_damped"],
  "sigma_nl / s": d["sigma_nl_Mpc_over_h"] / B.h / s,
  "theta_* (CMB acoustic angle)": 1.04110e-2,
  "Silk envelope at first peak": math.exp(-(0.0528 / B.k_silk) ** 1.4),
}
targets = {"d*_Boundary=A_PI/ln10": 0.5671432904097838 / math.log(10), "d*_run=0.246": 0.246, "Delta": 0.5671432904097838 - 0.246 * math.log(10), "A_PI": 0.5671432904097838}
hits = []; n = 0
for nm, v in cand.items():
    for form, x in ((nm, v), ("1/" + nm, 1 / v)):
        for tn, t in targets.items():
            n += 1
            if abs(x - t) / t <= 0.01: hits.append((form, x, tn, t, abs(x - t) / t))
allv = [v for v in cand.values()] + [1 / v for v in cand.values()]
spread_ln = math.log(max(allv) / min(allv))
expected = n * 0.02 / spread_ln
res["candidates"] = {k: v for k, v in cand.items()}
res["comparisons"] = n; res["hits_within_1pct"] = hits; res["expected_hits_if_random (n * 0.02 / ln-spread)"] = expected; res["ln_spread"] = spread_ln
print(json.dumps(res, indent=1, default=str))
