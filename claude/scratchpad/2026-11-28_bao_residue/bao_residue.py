#!/usr/bin/env python3
"""bao_residue.py -- the spectral residue of the baryon acoustic oscillations, computed (2026-11-28).

Model: Eisenstein & Hu 1998 (ApJ 496, 605; arXiv:astro-ph/9709112) fitting formulae for the matter transfer function with baryon oscillations (eqs 2-7, 10-24) and
their no-wiggle form (eqs 26, 28-31), at the Planck 2018 base-LCDM best-fit parameters (Planck 2018 VI, Table 1, Plik best fit; arXiv:1807.06209).  The fitting
formulae are accurate to about 5 % (EH98 sec. 3.3); a Boltzmann code (CAMB, CLASS) would be the proper check and was not installed (see the report).
Nothing here is fitted: every coefficient is the paper's, every cosmological parameter is Planck's.

Definitions (set BEFORE looking for any relation to d*):
  W(k)  = P(k)/P_nw(k) - 1   the oscillatory residue of the matter power spectrum (P_nw: EH98 no-wiggle form)
  s     = the sound horizon at the drag epoch, three ways (EH98 eq 6, EH98 eq 26, direct integral of c_s dz/H)
  the dominant spectral line of W(k): the Fourier-sine transform of k W(k) peaks at r = s
  xi(r) = the correlation function and its acoustic bump above the smooth no-wiggle xi_nw(r)
"""
import math, json
import numpy as np
from scipy import integrate

# ---- Planck 2018 VI Table 1, Plik best fit (TT,TE,EE+lowE+lensing)
obh2, och2, H0, ns, lnAs, sigma8 = 0.022383, 0.12011, 67.32, 0.96605, 3.0448, 0.8120
Tcmb, Neff = 2.7255, 3.046
h = H0 / 100.0; om = obh2 + och2; Om_h2 = om                      # Omega_0 h^2 (EH98's Omega_0: all non-relativistic matter)
fb = obh2 / om; fc = och2 / om; Th = Tcmb / 2.7                    # Theta_2.7
c_kms = 299792.458

# ---- EH98 scales
z_eq = 2.50e4 * Om_h2 * Th ** -4                                   # (2)
k_eq = 7.46e-2 * Om_h2 * Th ** -2                                  # (3), 1/Mpc
b1d = 0.313 * Om_h2 ** -0.419 * (1 + 0.607 * Om_h2 ** 0.674); b2d = 0.238 * Om_h2 ** 0.223
z_d = 1291 * Om_h2 ** 0.251 / (1 + 0.659 * Om_h2 ** 0.828) * (1 + b1d * obh2 ** b2d)   # (4)
R = lambda z: 31.5 * obh2 * Th ** -4 * (1000.0 / z)                # (5) R = 3 rho_b / 4 rho_gamma, rho_gamma ~ Theta^4
R_d, R_eq = R(z_d), R(z_eq)
s_eh6 = 2.0 / (3 * k_eq) * math.sqrt(6.0 / R_eq) * math.log((math.sqrt(1 + R_d) + math.sqrt(R_d + R_eq)) / (1 + math.sqrt(R_eq)))   # (6)
s_eh26 = 44.5 * math.log(9.83 / Om_h2) / math.sqrt(1 + 10 * obh2 ** 0.75)                                                        # (26)
k_silk = 1.6 * obh2 ** 0.52 * Om_h2 ** 0.73 * (1 + (10.4 * Om_h2) ** -0.95)                                                     # (7)
# direct integral, independent of EH98's closed form:  s = int_{z_d}^inf c_s dz / H(z)
Og_h2 = 2.4728e-5 * (Tcmb / 2.7255) ** 4; Or_h2 = Og_h2 * (1 + 0.2271 * Neff)
Hz = lambda z: math.sqrt(Om_h2 * (1 + z) ** 3 + Or_h2 * (1 + z) ** 4 + (h * h - Om_h2 - Or_h2)) * 100.0       # km/s/Mpc
cs = lambda z: c_kms / math.sqrt(3 * (1 + R(z) ))
s_dir = integrate.quad(lambda z: cs(z) / Hz(z), z_d, 1e9, limit=400, epsabs=1e-10, epsrel=1e-12)[0]

# ---- EH98 transfer function (eqs 8-24)
a1 = (46.9 * Om_h2) ** 0.670 * (1 + (32.1 * Om_h2) ** -0.532); a2 = (12.0 * Om_h2) ** 0.424 * (1 + (45.0 * Om_h2) ** -0.582)
alpha_c = a1 ** (-fb) * a2 ** (-fb ** 3)                                                  # (11)
bb1 = 0.944 / (1 + (458 * Om_h2) ** -0.708); bb2 = (0.395 * Om_h2) ** -0.0266
beta_c = 1.0 / (1 + bb1 * (fc ** bb2 - 1))                                                # (12)
G = lambda y: y * (-6 * math.sqrt(1 + y) + (2 + 3 * y) * math.log((math.sqrt(1 + y) + 1) / (math.sqrt(1 + y) - 1)))   # (15)
alpha_b = 2.07 * k_eq * s_eh6 * (1 + R_d) ** -0.75 * G((1 + z_eq) / (1 + z_d))             # (14)
beta_b = 0.5 + fb + (3 - 2 * fb) * math.sqrt((17.2 * Om_h2) ** 2 + 1)                      # (24)
beta_node = 8.41 * Om_h2 ** 0.435                                                          # (23)
def T0t(k, ac, bc):                                                                        # (19),(20)
    q = k / (13.41 * k_eq); C = 14.2 / ac + 386.0 / (1 + 69.9 * q ** 1.08)
    L = np.log(np.e + 1.8 * bc * q); return L / (L + C * q * q)
def T_full(k, s=s_eh6):
    k = np.asarray(k, float); ks = k * s
    f = 1.0 / (1 + (ks / 5.4) ** 4)
    Tc = f * T0t(k, 1.0, beta_c) + (1 - f) * T0t(k, alpha_c, beta_c)                      # (17)
    st = s / (1 + (beta_node / ks) ** 3) ** (1.0 / 3)                                      # (22)
    Tb = (T0t(k, 1.0, 1.0) / (1 + (ks / 5.2) ** 2) + alpha_b / (1 + (beta_b / ks) ** 3) * np.exp(-(k / k_silk) ** 1.4)) * np.sinc(k * st / np.pi)   # (21), j0 = sinc
    return fb * Tb + fc * Tc                                                               # (16)
def T_nowiggle(k, s=s_eh26):                                                               # (26),(28)-(31)
    k = np.asarray(k, float)
    aG = 1 - 0.328 * math.log(431 * Om_h2) * fb + 0.38 * math.log(22.3 * Om_h2) * fb ** 2
    Geff = Om_h2 / h * (aG + (1 - aG) / (1 + (0.43 * k * s) ** 4))                          # Omega_0 h = Om_h2/h
    q = k / h * Th ** 2 / (Om_h2 / h) * (Om_h2 / h) / Geff                                # q = k/(h Mpc^-1) Th^2 / Geff  with Geff = Gamma_eff
    q = (k / h) * Th ** 2 / Geff
    L0 = np.log(2 * np.e + 1.8 * q); C0 = 14.2 + 731.0 / (1 + 62.5 * q); return L0 / (L0 + C0 * q * q)

# ---- power spectrum normalised to sigma8 (top hat, 8 Mpc/h), z = 0 linear
def Pshape(k): return k ** ns * T_full(k) ** 2
kk = np.logspace(-4, 1.5, 60000)
Wth = lambda x: 3 * (np.sin(x) - x * np.cos(x)) / x ** 3
R8 = 8.0 / h
sig2 = np.trapezoid(kk * kk * Pshape(kk) * Wth(kk * R8) ** 2, kk) / (2 * np.pi ** 2)
A = sigma8 ** 2 / sig2
P = lambda k: A * Pshape(k)
Pnw = lambda k: A * np.asarray(k, float) ** ns * T_nowiggle(k) ** 2 * (T_full(0.02) / T_nowiggle(0.02)) ** 2   # no-wiggle, matched at k = 0.02/Mpc (the BAO-free range)

def run():
    out = {}
    out["inputs"] = {"obh2": obh2, "och2": och2, "H0": H0, "ns": ns, "sigma8": sigma8, "Tcmb": Tcmb, "Neff": Neff}
    out["scales"] = {"z_eq": z_eq, "k_eq_per_Mpc": k_eq, "z_drag_EH98": z_d, "R_drag": R_d, "k_Silk_per_Mpc": k_silk,
                     "s_EH98_eq6_Mpc": s_eh6, "s_EH98_eq26_Mpc": s_eh26, "s_direct_integral_Mpc": s_dir, "s_direct_integral_at_Planck_zdrag_1059.94": integrate.quad(lambda z: cs(z) / Hz(z), 1059.94, 1e9, limit=400)[0], "s_Planck_rdrag_Mpc": 147.049,
                     "s_over_Planck_eq6": s_eh6 / 147.049, "s_over_Planck_direct": s_dir / 147.049,
                     "s_h_Mpc_over_h": s_eh6 * h, "acoustic_wavenumber_pi_over_s_per_Mpc": math.pi / s_eh6, "period_dk_2pi_over_s_per_Mpc": 2 * math.pi / s_eh6, "period_dk_h_per_Mpc": 2 * math.pi / s_eh6 / h}
    # the residue W(k)
    k = np.linspace(0.005, 0.40, 30000)                       # 1/Mpc
    W = P(k) / Pnw(k) - 1
    sm = k * h                                                # in h/Mpc for reporting
    # extrema of W between k = 0.01 and 0.3 /Mpc
    ext = []
    for i in range(1, len(k) - 1):
        if (W[i] - W[i - 1]) * (W[i + 1] - W[i]) < 0 and 0.01 < k[i] < 0.30: ext.append((float(k[i]), float(W[i])))
    out["wiggle_extrema_k_per_Mpc_and_W"] = ext[:10]
    out["wiggle_amplitude_first_peak"] = max((w for kx, w in ext), default=None)
    # spectral line of the residue: sine transform of kW(k) Gaussian-windowed; peak at r ~ s
    r = np.linspace(60, 260, 801)
    wnd = np.exp(-(k / 0.25) ** 2)
    L = np.array([np.trapezoid(k * W * wnd * np.sin(k * rr), k) for rr in r])
    out["spectral_line_peak_Mpc"] = float(r[np.argmax(np.abs(L))]); out["spectral_line_peak_over_s"] = float(r[np.argmax(np.abs(L))] / s_eh6)
    # correlation function and the acoustic bump (linear and damped)
    kx = np.logspace(-4, 1.3, 200000)
    Sig2 = np.trapezoid(P(kx), kx) / (6 * np.pi ** 2)         # 1-D rms displacement squared (Zel'dovich), Mpc^2
    out["sigma_nl_Mpc_over_h"] = math.sqrt(Sig2) * h
    def xi(rr, damp):
        d = np.exp(-0.5 * kx * kx * Sig2) if damp else 1.0
        Pk = P(kx); Pn = Pnw(kx)
        return np.trapezoid(kx * kx * (Pn + (Pk - Pn) * d) * np.sinc(kx * rr / np.pi), kx) / (2 * np.pi ** 2), np.trapezoid(kx * kx * Pn * np.sinc(kx * rr / np.pi), kx) / (2 * np.pi ** 2)
    rs_grid = np.linspace(60, 160, 101)
    lin = [xi(rr, False) for rr in rs_grid]; dmp = [xi(rr, True) for rr in rs_grid]
    bump_lin = np.array([a - b for a, b in lin]); bump_dmp = np.array([a - b for a, b in dmp])
    out["xi_bump_peak_r_Mpc_linear"] = float(rs_grid[np.argmax(bump_lin)]); out["xi_bump_peak_r_Mpc_damped"] = float(rs_grid[np.argmax(bump_dmp)])
    out["xi_bump_height_linear"] = float(bump_lin.max()); out["xi_bump_height_damped"] = float(bump_dmp.max())
    full = np.array([a for a, b in dmp]); out["xi_at_bump_peak_damped"] = float(full[np.argmax(bump_dmp)])
    out["bump_fraction_of_xi_damped"] = float(bump_dmp.max() / full[np.argmax(bump_dmp)])
    out["xi_bump_peak_r_Mpc_over_h_damped"] = float(rs_grid[np.argmax(bump_dmp)] * h)
    # the Silk envelope at the first peaks, by closed form
    out["silk_envelope"] = {f"k={kv}": math.exp(-(kv / k_silk) ** 1.4) for kv in (0.05, 0.1, 0.2)}
    return out

if __name__ == "__main__":
    r = run(); print(json.dumps(r, indent=1))
