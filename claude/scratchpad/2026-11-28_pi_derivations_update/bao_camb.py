"""BAO ring from CAMB (independent of the Eisenstein-Hu fit): r_drag from the Boltzmann code's background, wiggle spacing from its linear P(k).
Planck 2018 TT,TE,EE+lowE+lensing best fit (Planck 2018 results VI, Table 2 last column; the values used in 2026-11-28_bao_residue): ombh2 0.022383, omch2 0.12011,
H0 67.32, ns 0.96605, As from sigma8 target fixed by As=2.1e-9 (the amplitude does not enter the wiggle spacing)."""
import json, numpy as np, camb
from scipy.interpolate import UnivariateSpline
pars = camb.set_params(H0=67.32, ombh2=0.022383, omch2=0.12011, ns=0.96605, As=2.1e-9, mnu=0.06, tau=0.0544, WantTransfer=True, kmax=2.0, redshifts=[0.0])
res = camb.get_results(pars)
der = res.get_derived_params()
rdrag = der['rdrag']; zdrag = der['zdrag']
kh, z, pk = res.get_matter_power_spectrum(minkh=1e-3, maxkh=1.0, npoints=4000)
h = pars.H0/100; k = kh*h; P = pk[0]/h**3          # k in 1/Mpc
lnk = np.log(k); lnP = np.log(P)
# smooth (no-wiggle) reference: low-order polynomial in ln k of ln P over the BAO range, standard smoother (not a physics model)
m = (k>0.02)&(k<0.4)
x = lnk[m]; y = lnP[m]
c = np.polyfit(x, y, 7); ref = np.polyval(c, x)
wig = np.exp(y-ref)-1.0
kk = k[m]
# zero crossings of the wiggle -> half-periods
sg = np.sign(wig); idx = np.where(sg[:-1]*sg[1:]<0)[0]
zc = kk[idx] - wig[idx]*(kk[idx+1]-kk[idx])/(wig[idx+1]-wig[idx])
dk_half = np.diff(zc)       # spacing between consecutive zero crossings = half period
print("rdrag", rdrag, "zdrag", zdrag)
print("zero crossings", zc)
print("half-period spacings", dk_half, "x rdrag/pi =", dk_half*rdrag/np.pi)
dk = 2*np.mean(dk_half[1:])   # skip the first (low-k, polynomial edge)
print("mean full period dk=", dk, " dk*rdrag/2 =", dk*rdrag/2)
json.dump({"camb_version": camb.__version__, "H0": 67.32, "ombh2": 0.022383, "omch2": 0.12011, "ns": 0.96605, "rdrag_Mpc": rdrag, "zdrag": zdrag,
           "zero_crossings_k_per_Mpc": [float(v) for v in zc], "half_period_spacings": [float(v) for v in dk_half]}, open("bao_camb.json","w"), indent=1)
