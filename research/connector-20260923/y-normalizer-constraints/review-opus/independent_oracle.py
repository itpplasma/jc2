# Independent oracle: numerical monodromy of the all-r control U=ab, V=sum c_j a^j b^(l(r-j)).
import numpy as np, sympy as sp, sys
from fractions import Fraction
from math import comb
def coeffs(r):
    l=2*r-1
    return [Fraction((-1)**(r-j)*comb(r,j), l*(r-j)-j) for j in range(r+1)]
def jac_check(r):
    a,b=sp.symbols('a b'); l=2*r-1; c=coeffs(r)
    U=a*b; V=sum(sp.Rational(c[j].numerator,c[j].denominator)*a**j*b**(l*(r-j)) for j in range(r+1))
    J=sp.diff(U,a)*sp.diff(V,b)-sp.diff(U,b)*sp.diff(V,a)
    return sp.expand(J-(a-b**l)**r)==0, sum(c)
def roots_b(r,U0,V0):
    c=[float(x) for x in coeffs(r)]; N=2*r*r
    p=np.zeros(N+1,dtype=complex)           # p[k] = coeff of b^(N-k)
    for j in range(r+1): p[N-2*r*(r-j)]+=c[j]*U0**j
    p[N-r]-=V0
    return np.roots(p)
def track(r,path,steps):
    cur=roots_b(r,*path(0.0)); start=cur.copy()
    for k in range(1,steps+1):
        new=roots_b(r,*path(k/steps))
        D=np.abs(cur[:,None]-new[None,:]); idx=D.argmin(1)
        if len(set(idx))!=len(idx): raise RuntimeError("ambiguous matching")
        sep=np.min(np.abs(new[:,None]-new[None,:])+np.eye(len(new))*1e9)
        if D[np.arange(len(cur)),idx].max()>0.3*sep: raise RuntimeError("step too large")
        cur=new[idx]
    perm=[int(np.abs(start-x).argmin()) for x in cur]
    return perm,start
def cycles(p):
    seen=set(); out=[]
    for i in range(len(p)):
        if i in seen: continue
        cyc=[]; j=i
        while j not in seen: seen.add(j); cyc.append(j); j=p[j]
        out.append(cyc)
    return out
def compose(p,q): return [q[p[i]] for i in range(len(p))]  # first p then q
for r in [2,3]:
    ok,Cr=jac_check(r); l=2*r-1; Cr=float(Cr); delta=0.05*abs(Cr)
    base=(1.0+0j, Cr+delta)
    m=lambda t:(1.0+0j, Cr+delta*np.exp(2j*np.pi*t))
    h=lambda t:(np.exp(2j*np.pi*2*t), np.exp(2j*np.pi*l*t)*(Cr+delta))
    pm,st=track(r,m,4000); ph,_=track(r,h,20000)
    cm=cycles(pm); ch=cycles(ph)
    long_cyc=[set(c) for c in cm if len(c)>1]
    act=[]
    for S in long_cyc:
        T={ph[i] for i in S}; act.append([k for k,S2 in enumerate(long_cyc) if S2==T])
    commute = compose(pm,ph)==compose(ph,pm)
    print(f"r={r}: J ok={ok}, mu={len(st)}, m-cycle type={sorted(len(c) for c in cm)}, "
          f"h-cycle type={sorted(len(c) for c in ch)}, [m,h]=1:{commute}, "
          f"h on missing m-cycles={[a[0] for a in act]}")
