#!/usr/bin/env python
# SPDX-License-Identifier: GPL-3.0-only
"""Lagrangian -> Hamiltonian for every Lagrangian in the project (PREREG.md, same directory, written first).
Run with the ValaQuenta venv:  ValaQuenta/.venv/bin/python -I? (no: needs the repo on sys.path, so plain python with VQ path)
Every result line says COMPUTED / CITED / INPUT.  Disagreements are printed, never closed."""
import sys, math, inspect, json
import numpy as np, sympy as sp
from scipy import integrate

VQ = "/home/rendier/Projects/ThePlace"
sys.path.insert(0, VQ)
from ValaQuenta.engines.physics.lagrangian import maths as NN
from ValaQuenta.engines.physics.witches_hat import maths as WH, action as WA
from ValaQuenta.engines.operators.h_rb_hat import maths as RB

OUT = {}
def rec(key, **kw):
    OUT[key] = kw
    print(f"[{key}] " + "; ".join(f"{k}={v}" for k, v in kw.items()))

def legendre(L, qd, p):
    """Return (rank of velocity Hessian, H if regular else None)."""
    Hs = sp.hessian(L, qd); rank = Hs.rank()
    if rank < len(qd): return rank, None
    sol = sp.solve([sp.Eq(pi, sp.diff(L, v)) for pi, v in zip(p, qd)], qd, dict=True)[0]
    H = sp.simplify(sum(pi*sol[v] for pi, v in zip(p, qd)) - L.subs(sol))
    return rank, H

# ---------------------------------------------------------------- P1: L_NN as coded
fn = {"L_kinetic": NN.L_kinetic, "L_matter": NN.L_matter, "L_bias": NN.L_bias, "L_coupling": NN.L_coupling, "polar_lagrangian": NN.polar_lagrangian}
params = {k: list(inspect.signature(v).parameters) for k, v in fn.items()}
fs = list(NN.FieldState._fields)
vel_like = [n for ps in list(params.values()) + [fs] for n in ps if any(s in n.lower() for s in ("dot", "vel", "deriv", "grad", "d_dt", "momentum"))]
rec("P1_L_NN_as_coded", args=params, FieldState_fields=fs, velocity_like_arguments=vel_like,
    verdict=("SINGULAR: no velocity argument anywhere, velocity Hessian rank 0, p = dL/dqdot = 0" if not vel_like else "HAS velocity-like args"))
b1, b2, v1, v2 = sp.symbols("b1 b2 v1 v2", real=True)
L_alg = sp.Function("L")(b1, b2)    # coded L depends on (beta, psi, A, g, mu2, lam) only: derivative wrt any velocity = 0
rank_NN = sp.hessian(sp.Integer(0)*v1 + L_alg, (v1, v2)).rank()
rec("P1_rank", rank=rank_NN, n=2, COMPUTED="sympy rank of the velocity Hessian of an L with no velocity dependence")

# ---------------------------------------------------------------- P2: L_NN + restored kinetic term (INPUT)
PHI = float(getattr(WH, "PHI", getattr(NN, "PHI", (1+5**0.5)/2)))
mu, lam, g, p1, p2 = sp.symbols("mu lam g p1 p2", real=True)
psi = (1.0, 0.0)
r2 = b1**2 + b2**2
Vvap = (sp.Rational(1, 2)*mu*r2 + lam*r2**2/4 + g*(psi[0]*b1 + psi[1]*b2))/sp.Float(PHI)      # 'ssb' convention, as lagrangian_vap
L2 = (v1**2 + v2**2)/2 - Vvap                                                                    # INPUT: kinetic term restored by me
rank2, H2 = legendre(L2, (v1, v2), (p1, p2))
H2_expected = (p1**2 + p2**2)/2 + Vvap
vals = {mu: -1.0, lam: 0.5, g: 0.01}
m = WH.lagrangian_vap(mu_sq=-1.0, lam=0.5, g=0.01, psi=psi, convention="ssb")
pt = [(0.3, -0.7), (1.1, 0.2), (-0.5, 0.9)]
codeV = [float(m["V2"](x, y)) for x, y in pt]; symV = [float(Vvap.subs(vals).subs({b1: x, b2: y})) for x, y in pt]
rec("P2_L_NN_plus_kinetic", rank=rank2, H=str(H2), diff_from_p2half_plus_V=str(sp.simplify(H2 - H2_expected)),
    sympy_V_vs_code_V_maxdiff=float(np.max(np.abs(np.array(codeV) - np.array(symV)))), INPUT="kinetic term 1/2|beta_dot|^2 restored from the L_bias docstring, mine")

# ---------------------------------------------------------------- P3: L_SM hat
mu2, lam_s = sp.symbols("mu2 lam_s", positive=True)
V_sm = -mu2*r2/2 + lam_s*r2**2/4
rank3, H3 = legendre((v1**2 + v2**2)/2 - V_sm, (v1, v2), (p1, p2))
rec("P3_L_SM", rank=rank3, H=str(H3), diff=str(sp.simplify(H3 - ((p1**2 + p2**2)/2 + V_sm))), CITED="witches_hat.maths.lagrangian_sm: V = -mu^2 h^2/2 + lam h^4/4")

# ---------------------------------------------------------------- P4: L_dynamic proxy: moving hat
sm = WH.lagrangian_sm(mu2=1.0, lam=1.0)      # natural units R = 1; INPUT (no framework constant)
V2, grad = WH.model_plane(sm)
def run(u, T=6.0):
    u = np.asarray(u, float)
    def rhs(t, y):
        c = u*t; gx, gy = grad(y[0] - c[0], y[1] - c[1]); gx, gy = float(gx), float(gy)
        return [y[2], y[3], -gx, -gy, -(u[0]*gx + u[1]*gy)]
    ts = np.linspace(0, T, 4001)
    s = integrate.solve_ivp(rhs, (0, T), [1.2, 0.1, 0.0, 0.3, 0.0], t_eval=ts, rtol=1e-12, atol=1e-14, method="DOP853")
    q, p, acc = s.y[:2].T, s.y[2:4].T, s.y[4]
    H = 0.5*np.sum(p*p, 1) + np.array([float(V2(q[i, 0] - u[0]*ts[i], q[i, 1] - u[1]*ts[i])) for i in range(len(ts))])
    h = H - (p @ u)
    return dict(dH_final=float(H[-1] - H[0]), max_dH=float(np.max(np.abs(H - H[0]))), identity=float(np.max(np.abs((H - H[0]) - acc))), h_drift=float(np.max(np.abs(h - h[0]))))
u0 = (0.6, 0.0)
r1, r2_ = run(u0), run((1.2, 0.0)); r0 = run((0.0, 0.0))
rec("P4_L_dynamic_proxy_u0.6", **r1); rec("P4_L_dynamic_proxy_u1.2", **r2_); rec("P4_static_control_u0", **r0)
rec("P4_verdict", H_not_conserved=(r1["max_dH"] > 1e-3), identity_ok=(r1["identity"] < 1e-9), h_comoving_conserved=(r1["h_drift"] < 1e-8 and r2_["h_drift"] < 1e-8),
    NOTE="proxy only: the J_red dJ_blue/dt term of L_dynamic is NOT in code (wiki 52); this is mechanics in a moving background, wiki 51 'established home'")

# ---------------------------------------------------------------- P5/P6: L_(I|O)
c = sp.symbols("c", positive=True)
rankIO, HIO = legendre(c*sp.sqrt(v1**2 + v2**2), (v1, v2), (p1, p2))
pv = [sp.diff(c*sp.sqrt(v1**2 + v2**2), v) for v in (v1, v2)]
Hcanon = sp.simplify(sum(pi*v for pi, v in zip(pv, (v1, v2))) - c*sp.sqrt(v1**2 + v2**2))
pnorm = sp.simplify(sp.sqrt(sum(pi**2 for pi in pv)))
rec("P5_L_IO", rank=rankIO, n=2, canonical_H=str(Hcanon), abs_p=str(pnorm), verdict="SINGULAR (rank n-1): H = 0, constraint |p| = c = e^-E")
mod = WH.lagrangian_sm(mu2=1.0, lam=1.0)
V2m, _ = WH.model_plane(mod); top = WH.hilltop(mod); R = mod["brim_radius"]
rows = []
for aim in (0.0, 0.1, 0.2, 0.4):
    path = WH.trace_plane(mod, (R, 0.0), top, aim, None)
    x, y = path["x"], path["y"]; E = float(V2m(*top))
    z = np.array([float(V2m(a, b)) for a, b in zip(x, y)])
    c_i = np.sqrt(np.maximum(2*(E - z), 0.0)); seg = np.hypot(np.diff(x), np.diff(y))
    Wq = float(np.sum(0.5*(c_i[:-1] + c_i[1:])*seg)); Wc = float(path["W"][-1])
    rows.append(dict(aim=aim, W_code=Wc, W_jacobi_quadrature=Wq, rel_diff=abs(Wc - Wq)/abs(Wc)))
rec("P6_W_vs_jacobi", rows=rows, COMPUTED="trace_plane leapfrog int v.v dt  vs  int sqrt(2(E-V)) |dq| trapezoid along the same points")

# ---------------------------------------------------------------- P7 / P7b: H_RB backward
x, q, pp, G, g2, g3 = sp.symbols("x q pp G g2 g3", real=True)
wp = 1/x**2 + g2*x**2/20 + g3*x**4/28 + g2**2*x**6/1200            # CITED: h_rb_hat.blue_energy_weierstrass as coded (4-term Laurent)
chk = max(abs(float(wp.subs({x: xv, g2: 1.0, g3: 0.0})) - RB.blue_energy_weierstrass(xv, 1.0, 0.0)) for xv in (0.4, 1.0, 2.3))
xd = sp.symbols("xd", real=True)
Hblue = pp**2/2 + wp
# inverse direction: start from H, ask for L
rank_blue_H = sp.hessian(Hblue, (pp,)).rank(); rank_red_H = sp.hessian(x*pp, (pp,)).rank()
Lblue = sp.simplify(pp*xd - Hblue).subs(pp, xd)
rec("P7_H_RB_channels", code_vs_sympy_wp_maxdiff=chk, blue_Hessian_pp_rank=rank_blue_H, red_Hessian_pp_rank=rank_red_H,
    L_blue=str(Lblue), red_verdict="SINGULAR (H linear in p): xdot = x independent of p; first-order form L = p(xdot - x)")
Hsum = G*(pp**2/2 + x*pp + wp)
sol = sp.solve(sp.Eq(xd, sp.diff(Hsum, pp)), pp)[0]
Lsum = sp.simplify(sol*xd - Hsum.subs(pp, sol))
Lexp = (xd - G*x)**2/(2*G) - G*wp
rec("P7b_sigma_RB_one_prime", rank=sp.hessian(Hsum, (pp,)).rank(), L=str(Lsum), diff_from_prediction=str(sp.simplify(Lsum - Lexp)))
Gtot = sum(RB.geometric_coupling(pr, 0.5) for pr in RB.PRIMES[:20])
rec("P7b_G_total_sigma_half_20primes", G=Gtot, CITED="h_rb_hat.geometric_coupling")

# ---------------------------------------------------------------- P8 / P9: the comparison
def wp_num(r): return RB.blue_energy_weierstrass(float(r), 1.0, 0.0)
rr = np.linspace(0.2, 3.0, 57)
vv = np.array([float(m["V2"](r, 0.0)) for r in rr]); ww = np.array([wp_num(r) for r in rr])
rec("P8_potential_native_units", max_abs_diff=float(np.max(np.abs(vv - ww))), V_vap_at_r0p2=float(vv[0]), wp_at_r0p2=float(ww[0]),
    V_vap_range=[float(vv.min()), float(vv.max())], wp_range=[float(ww.min()), float(ww.max())], units="native, no rescaling")
m0 = WH.lagrangian_vap(mu_sq=-1.0, lam=0.5, g=0.0, psi=psi, convention="ssb")
th = np.random.default_rng(1).uniform(0, 2*math.pi, 200); rad = np.random.default_rng(2).uniform(0.1, 2, 200)
def so2_dev(model):
    V = model["V2"]; a = 0.7
    X, Y = rad*np.cos(th), rad*np.sin(th); X2, Y2 = rad*np.cos(th + a), rad*np.sin(th + a)
    return float(np.max(np.abs(np.asarray(V(X, Y)) - np.asarray(V(X2, Y2)))))
rec("P8_symmetry", SO2_deviation_hat_g0=so2_dev(m0), SO2_deviation_hat_g0p01=so2_dev(m), wp_dimension=1)
# critical points of the 1-D radial profile
from scipy.optimize import brentq
dV = lambda r: float(m0["grad"](r, 0.0)[0]); dW = lambda r: (wp_num(r + 1e-5) - wp_num(r - 1e-5))/2e-5
rs = np.linspace(0.05, 4, 400)
def zeros(f): return [round(brentq(f, a, b), 6) for a, b in zip(rs[:-1], rs[1:]) if f(a)*f(b) < 0]
rec("P8_critical_points", hat_radial_g0=["r=0 (origin, maximum: V''<0)"] + zeros(dV), wp_x=zeros(dW),
    wp_second_derivative_at_crit=[(wp_num(z + 1e-3) - 2*wp_num(z) + wp_num(z - 1e-3))/1e-6 for z in zeros(dW)])
lamb = 3.0
Hvap = lambda x_, p_: 0.5*p_**2 + float(m0["V2"](x_, 0.0)); Hxp = lambda x_, p_: x_*p_
rec("P8_scale_invariance", xp_dev=abs(Hxp(0.7, 1.3) - Hxp(0.7*lamb, 1.3/lamb)), H_hat_dev=abs(Hvap(0.7, 1.3) - Hvap(0.7*lamb, 1.3/lamb)),
    H_wp_dev=abs((0.5*1.3**2 + wp_num(0.7)) - (0.5*(1.3/lamb)**2 + wp_num(0.7*lamb))))
rec("P9_control", self_vs_self=float(np.max(np.abs(ww - ww))), wp_vs_wp_plus_0p5=float(np.max(np.abs(ww - (ww + 0.5)))), note="the comparison returns 0 for identical and non-zero for shifted: it can say no")
json.dump(OUT, open("results_2026-12-18.json", "w"), indent=1, default=str)
