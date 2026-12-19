# Chase of the first run (run_2026-12-18.txt): (A) are midpoints a leak?  (B) a clean null.  (C) which primes carry the fit?
import math, json, numpy as np, sys
sys.argv = ["x"]
src = open("zeta_prime_orbits.py").read().split("XS = [10")[0]      # reuse g, theta, primes_upto, prime_powers, SP, R2r (no re-run of the sweep)
exec(src)
LIM = 3000**2; pl = primes_upto(LIM); lnp, m, n = prime_powers(pl, LIM)
out = {}
# (A) BLIND sample: t uniform at random in [20, 21900], N(t) counted from the table, no zero position used to pick t
rng = np.random.default_rng(7); tb = np.sort(rng.uniform(20, 21900, 1500))
Nb = np.searchsorted(g, tb); Szb = Nb - theta(tb)/math.pi - 1
print(f"blind sample: mean S={Szb.mean():.4f} sd={Szb.std():.4f}  (midpoint sample sd was {Sz.std():.4f})")
out["blind"] = {}
for x in (10, 30, 100, 300, 1000, 3000):
    R2, r = R2r(Szb, SP(tb, lnp, m, n, x, "selberg")); out["blind"][x] = dict(R2=R2, r=r); print(f"BLIND selberg x={x:5d} R2={R2:8.4f} r={r:7.4f}", flush=True)
# (C) nested prime sets, unweighted, no cutoff other than the set, on BOTH samples
print("nested prime sets (all powers up to 1e6, Selberg-style no weights), BLIND sample and MIDPOINT sample:")
out["nested"] = {}
for P in (2, 3, 5, 7, 11, 13, 29, 97):
    sel = np.isin(np.round(np.exp(lnp)).astype(int), [q for q in pl if q <= P]) & (n <= 1e6)
    for name, tt, S0 in (("blind", tb, Szb), ("mid", t, Sz)):
        R2, r = R2r(S0, SP(tt, lnp[sel], m[sel], n[sel], 1e3, "sharp")); out["nested"][f"{name}_p<={P}"] = dict(R2=R2, r=r)
    print(f"  primes <= {P:3d}: blind R2={out['nested'][f'blind_p<={P}']['R2']:7.3f} r={out['nested'][f'blind_p<={P}']['r']:6.3f} | mid R2={out['nested'][f'mid_p<={P}']['R2']:7.3f} r={out['nested'][f'mid_p<={P}']['r']:6.3f}")
# (B) clean null: SHUFFLE the primes inside blocks of 8 consecutive primes (keeps each term's amplitude 1/(m sqrt n) class, breaks which prime owns which frequency)
pidx = np.searchsorted(pl, np.round(np.exp(lnp)).astype(int))                 # index of the prime of each prime power
out["shuffle"] = {}
for x in (30, 100, 300, 1000):
    keep = n <= x*x
    for seed in range(8):
        r_ = np.random.default_rng(500+seed); perm = np.arange(len(pl))
        for b in range(0, len(pl), 8): blk = perm[b:b+8].copy(); r_.shuffle(blk); perm[b:b+8] = blk
        lnp2 = np.log(pl[perm[pidx]].astype(float))                            # the frequency now belongs to a neighbouring prime; amplitude/weights stay with the original n
        for name, tt, S0 in (("blind", tb, Szb),):
            R2, r = R2r(S0, SP(tt, lnp2, m, n, x, "selberg")); out["shuffle"][f"{name}_x{x}_seed{seed}"] = dict(R2=R2, r=r)
    rs = [out["shuffle"][f"blind_x{x}_seed{s}"] for s in range(8)]
    print(f"SHUFFLED primes x={x:5d} (8 seeds, blind): R2 max={max(a['R2'] for a in rs):7.3f} min={min(a['R2'] for a in rs):7.3f} | |r| max={max(abs(a['r']) for a in rs):6.3f}", flush=True)
json.dump(out, open("chase_results_2026-12-18.json", "w"), indent=1, default=str)
