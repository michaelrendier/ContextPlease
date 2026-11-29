import math, time, numpy as np
REF = math.pi
def simpson(f, a, b, n):
    x = np.linspace(a, b, n+1); y = f(x); h=(b-a)/n
    return h/3*(y[0]+y[-1]+4*y[1:-1:2].sum()+2*y[2:-1:2].sum())
def stefan_boltzmann():
    f = lambda x: np.where(x==0, 0.0, x**3/np.expm1(np.where(x==0,1.0,x)))
    I = simpson(f, 0.0, 100.0, 400000)
    return (15*I)**0.25
def bernoulli(n):
    from fractions import Fraction
    from math import comb
    B=[Fraction(1)]
    for m in range(1,n+1):
        B.append(-sum(comb(m+1,k)*B[k] for k in range(m))/Fraction(m+1))
    return B
def zeta_even(n=10, N=2000):
    B=bernoulli(2*n)[2*n]
    z = sum(k**(-2.0*n) for k in range(1,N))   # tail ~ N^{1-2n}/(2n-1)
    return (2*z*math.factorial(2*n)/abs(B))**(1/(2*n))/2
def gauss_circle_divisors(M=200000):
    d=np.arange(1,M+1,2); s=np.where(((d-1)//2)%2==0,1,-1)
    tot=4*int((s*(M//d)).sum())     # sum_{k<=M} r2(k)
    return (1+tot)/M
def jacobi4(M=200000):
    d=np.arange(1,M+1); d=d[d%4!=0]
    tot=8*int((d*(M//d)).sum())
    return math.sqrt(2*(1+tot))/M
def ball_slices(nmax=8, order=40):
    xg,wg=np.polynomial.legendre.leggauss(order)
    t=(3*xg-xg**3)/2; dt=3*(1-xg**2)/2*wg
    s=(1-xg**2)*np.sqrt(4-xg**2)/2    # sqrt(1-t^2), smooth in x
    V=[1.0, 2.0]
    for n in range(2,nmax+1):
        V.append(float(np.sum(dt*V[n-1]*s**(n-1))))
    return V
def schw_sweep(eps, h=2e-4):
    # u'' + u = 3 eps? units M=1, b=1/eps : u'' + u = 3u^2 ; u(0)=0 u'(0)=eps
    f=lambda y: np.array([y[1],3*y[0]**2-y[0]])
    y=np.array([0.0,eps]); phi=0.0
    while True:
        k1=f(y);k2=f(y+h/2*k1);k3=f(y+h/2*k2);k4=f(y+h*k3);yn=y+h/6*(k1+2*k2+2*k3+k4)
        if yn[0]<0 and phi>0.5:
            # linear interp crossing
            return phi + h*y[0]/(y[0]-yn[0])
        y=yn; phi+=h
for name,fn in [("stefan",stefan_boltzmann),("zeta_even",zeta_even),("gcd",gauss_circle_divisors),("jac4",jacobi4)]:
    t=time.time(); v=fn(); print(name,v,abs(v-REF),round(time.time()-t,2))
V=ball_slices(); print("ball",V[:6], abs(V[2]-REF), V[4]/V[2]**2, V[6]/V[2]**3)
t=time.time()
e=[2e-2,1e-2,5e-3]
S=[schw_sweep(x) for x in e]; print(S,time.time()-t)
# Richardson: S(e)=pi+4e+c e^2
r1=[2*S[i+1]-S[i] for i in range(2)]; r2=(4*r1[1]-r1[0])/3
print("sweep limit",r1,r2,abs(r2-REF))
print("---- richardson levels")
e0=4e-3; es=[e0/2**k for k in range(4)]
S=[schw_sweep(x,h=1e-4) for x in es]
T=[S]
for lev in range(1,4):
    prev=T[-1]; T.append([(2**lev*prev[i+1]-prev[i])/(2**lev-1) for i in range(len(prev)-1)])
for lv in T: print([abs(v-REF) for v in lv])
