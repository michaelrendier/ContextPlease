import math, time, numpy as np, mpmath as mp
REF=math.pi
t=time.time()
Z=[float(mp.zetazero(n).imag) for n in range(1,201)]
print("zeros",time.time()-t)
from scipy.optimize import brentq
def c_est(n,g):
    f=lambda c: (g/c)*(math.log(g/c)-1)+7/8-(n-0.5)
    return brentq(f,1.0,20.0)
cs=[c_est(n+1,g) for n,g in enumerate(Z)]
for k in (20,50,100,150,200): print(k, cs[k-1], abs(cs[k-1]-2*REF)/(2*REF))
print("mean last half", np.mean(cs[100:]), abs(np.mean(cs[100:])/2-REF))
