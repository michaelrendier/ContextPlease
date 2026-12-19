# Second chase: a null that breaks the frequencies (jitter ln p by u~U(-w,w)), and the lag scan on the BLIND sample. Keeps chase_leak_and_null.py as it was.
import math, json, numpy as np, sys
src = open("zeta_prime_orbits.py").read().split("XS = [10")[0]; exec(src)
LIM = 3000**2; pl = primes_upto(LIM); lnp, m, n = prime_powers(pl, LIM)
rng = np.random.default_rng(7); tb = np.sort(rng.uniform(20, 21900, 1500)); Nb = np.searchsorted(g, tb); Szb = Nb - theta(tb)/math.pi - 1   # same blind sample as chase 1
pidx = np.searchsorted(pl, np.round(np.exp(lnp)).astype(int)); out = {"jitter": {}, "lag_blind": {}, "window": {}}
for w in (0.0005, 0.005, 0.05):
    for x in (100, 1000):
        rs = []
        for seed in range(8):
            u = np.random.default_rng(900+seed).uniform(-w, w, len(pl)); lnp2 = np.log(pl.astype(float))[pidx] + u[pidx]
            rs.append(R2r(Szb, SP(tb, lnp2, m, n, x, "selberg")))
        out["jitter"][f"w{w}_x{x}"] = rs
        print(f"JITTER w={w:<7} x={x:5d}: R2 max={max(a[0] for a in rs):7.3f} min={min(a[0] for a in rs):7.3f}  r in [{min(a[1] for a in rs):6.3f},{max(a[1] for a in rs):6.3f}]", flush=True)
for k in (-8, -4, -2, -1, -0.5, 0, 0.5, 1, 2, 4, 8):
    R2, r = R2r(Szb, SP(tb + k*spacing, lnp, m, n, 1000, "selberg")); out["lag_blind"][k] = dict(R2=R2, r=r)
print("lag scan BLIND x=1000 (units of mean spacing):", {k: round(v["r"], 3) for k, v in out["lag_blind"].items()})
# does the fit depend on t?  R2 in five t-windows, x=1000
Sp = SP(tb, lnp, m, n, 1000, "selberg")
for a, b in ((20, 4400), (4400, 8800), (8800, 13200), (13200, 17600), (17600, 21900)):
    s = (tb >= a) & (tb < b); out["window"][f"{a}-{b}"] = R2r(Szb[s], Sp[s]); print(f"window t in [{a},{b}): n={s.sum()} R2={out['window'][f'{a}-{b}'][0]:.3f} r={out['window'][f'{a}-{b}'][1]:.3f}")
json.dump(out, open("chase2_results_2026-12-18.json", "w"), indent=1, default=str)
