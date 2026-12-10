import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
N=900; L=2.0; xs=np.linspace(-L,L,N); Z0=(xs[None,:]+1j*xs[:,None]); pw=10; c=1.0; sp=1.0
def run(step, name, iters=120, bail=1e12):
    z=Z0.copy(); alive=np.ones(z.shape,bool); n=np.zeros(z.shape,int)
    with np.errstate(all='ignore'):
        for k in range(iters):
            zn=step(z); bad=~np.isfinite(zn)|(np.abs(zn)>bail); alive&=~bad; zn=np.where(alive,zn,z); conv=np.abs(zn-z)<1e-12
            n=np.where(alive&~conv&(n==0)|False,n,n); z=zn
            n+=alive&(np.abs(z)>0)&(~conv)
    return z,alive,n
# (A) Rootfinding formula, method "Stirling": z - f / F'(z - f), F = z^pw - c
def stirA(z):
    f=z**pw-c; g=pw*(z-f)**(pw-1); return z-sp*f/g
# (B) OM_Stirling2, version 0, as written: f=z^pw-c ; a=pw*f^(pw-1) ; z - sp*(z-f)/(1-a)
def stirB(z):
    f=z**pw-c; a=pw*f**(pw-1); return z-sp*(z-f)/(1-a)
fig,ax=plt.subplots(1,2,figsize=(14,7))
for k,(fn,name) in enumerate(((stirA,'(A) Rootfinding "Stirling", F = z^10 - 1'),(stirB,'(B) OM_Stirling2 v0 as written'))):
    z,alive,n=run(fn,name)
    fin=z[alive&np.isfinite(z)]
    # distinct limits
    lim=np.round(z[alive],5); u,counts=np.unique(lim[np.isfinite(lim)],return_counts=True)
    order=np.argsort(-counts)[:14]
    print(name, '| alive fraction %.3f | distinct limits (rounded 5) %d | top limits (|z|, arg/2pi, share): %s' % (alive.mean(), len(u), [(round(abs(u[i]),4), round(np.angle(u[i])/(2*np.pi),4), round(counts[i]/alive.sum(),3)) for i in order[:12]]))
    ang=np.where(alive,np.angle(z),0); img=np.where(alive,(ang+np.pi)/(2*np.pi),np.nan)
    ax[k].imshow(img,extent=(-L,L,-L,L),origin='lower',cmap='twilight'); ax[k].set_title(name); ax[k].set_xticks([]); ax[k].set_yticks([])
plt.tight_layout(); plt.savefig('stirling.png',dpi=70)
