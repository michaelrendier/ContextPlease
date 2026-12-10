import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
# General_Sterling_10 (amm.ufm; formulas from Sterlingware by S. C. Ferguson, converted by S0lo), defaults: seed 1, fn1 sin, fn2 cos, p1=p2=p3=1, p4=3, ex1=3, ex2=2, pix=1, usepixel
def render(cx, cy, half, N=800, maxiter=250, seed=1.0, p1=1,p2=1,p3=1,p4=3,ex1=3,ex2=2,pix=1):
    xs=np.linspace(cx-half,cx+half,N); C=xs[None,:]+1j*(xs[:,None]-cx+cy)
    z=C*seed; state=np.zeros(C.shape,int)   # 0 running, 1 converged (|step|<=1e-25), 2 escaped (|step|>=1e20)
    it=np.zeros(C.shape,int)
    with np.errstate(all='ignore'):
        for k in range(maxiter):
            z1=z
            zn=p1*z-(p2*z**ex1*np.sin(z)-p3)/(p4*z**ex2*np.cos(z))+C**pix
            step=np.abs(z1-zn); run=(state==0)
            conv=run&(step<=1e-25); esc=run&((step>=1e20)|~np.isfinite(step))
            state[conv]=1; state[esc]=2; it[conv|esc]=k
            z=np.where(run&~conv&~esc,zn,z)
    it[state==0]=maxiter
    return C,z,state,it
fig,axs=plt.subplots(1,3,figsize=(18,6))
for ax,(cx,cy,h) in zip(axs,((0,0,3.0),(0,0,1.0),(0.0,0.0,0.3))):
    C,z,state,it=render(cx,cy,h)
    print('window half-width %.1f: converged %.3f, escaped %.3f, unfinished at 250 %.3f' % (h,(state==1).mean(),(state==2).mean(),(state==0).mean()))
    img=np.where(state==1,np.log1p(it),np.nan); ax.imshow(img,extent=(-h,h,-h,h),origin='lower',cmap='magma'); 
    ax.imshow(np.where(state==0,1.0,np.nan),extent=(-h,h,-h,h),origin='lower',cmap='gray',vmin=0,vmax=1); ax.imshow(np.where(state==2,1.0,np.nan),extent=(-h,h,-h,h),origin='lower',cmap='Blues',vmin=0,vmax=2)
    ax.set_title('General_Sterling_10, |c| window %.1f (dark = converged; white = unfinished; blue = escaped)'%h,fontsize=9); ax.set_xticks([]);ax.set_yticks([])
plt.tight_layout(); plt.savefig('gs10.png',dpi=65)
