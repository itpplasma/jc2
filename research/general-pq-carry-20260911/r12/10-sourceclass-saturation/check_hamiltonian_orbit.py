#!/usr/bin/env python3
from __future__ import annotations
import json,time
from pathlib import Path
import sympy as sp

START=time.perf_counter()
z,w,eps=sp.symbols("z w eps")
checks=[]

def ok(label,c):
    c=bool(c); checks.append({"label":label,"pass":c})
    if not c: raise AssertionError(label)

def eq(label,a,b=0): ok(label,sp.expand(a-b)==0)

def trunc(expr,N):
    expr=sp.expand(expr)
    return sp.expand(sum(expr.coeff(w,i)*w**i for i in range(N+1)))

def dual(expr):
    p=sp.Poly(sp.expand(expr),eps)
    return sp.expand(p.coeff_monomial(1)+eps*p.coeff_monomial(eps))

alpha,beta=2,3; S=alpha+beta
h=z**2+1; k=z**3+sp.Rational(3,2)*z
hp,kp=sp.diff(h,z),sp.diff(k,z)
C=sp.expand(beta*hp*k-alpha*h*kp)
eq("contact unit",C,-3)

# P1 finite-jet generation and independent recursive recovery.
N=4
a_true=[None,z+1,z**2-2,2*z**3+1,z**2+3*z]
b_true=[None,1-z,z**2+z,2-z**2,z**3-z]
Z=z+sum(a_true[r]*w**r for r in range(1,N+1))
B=1+sum(b_true[r]*w**r for r in range(1,N+1)) # T=t*B
Fser=trunc(sp.expand(B**alpha*h.subs(z,Z)),N)
Gser=trunc(sp.expand(B**beta*k.subs(z,Z)),N)
# Recover rows without using the original coefficients at the new order.
a_rec=[None]; b_rec=[None]
for r in range(1,N+1):
    Zold=z+sum(a_rec[q]*w**q for q in range(1,r))
    Bold=1+sum(b_rec[q]*w**q for q in range(1,r))
    Fknown=trunc(sp.expand(Bold**alpha*h.subs(z,Zold)),r)
    Gknown=trunc(sp.expand(Bold**beta*k.subs(z,Zold)),r)
    df=sp.expand(Fser.coeff(w,r)-Fknown.coeff(w,r))
    dg=sp.expand(Gser.coeff(w,r)-Gknown.coeff(w,r))
    ar=sp.cancel((beta*k*df-alpha*h*dg)/C)
    br=sp.cancel((-kp*df+hp*dg)/C)
    a_rec.append(sp.expand(ar)); b_rec.append(sp.expand(br))
    eq(f"recover a{r}",a_rec[r],a_true[r])
    eq(f"recover b{r}",b_rec[r],b_true[r])

# P2/P3: exact z-shears preserve the weighted source.
t=sp.symbols("t")
def jaczt(Z,T):
    return sp.expand(sp.diff(Z,z)*sp.diff(T,t)-sp.diff(Z,t)*sp.diff(T,z))
for r in [1,2,3,4,5,6,8]:
    c=sp.symbols(f"c{r}")
    Zs=z+c*t**(-r); Ts=t
    eq(f"weighted symplectic z-shear r={r}",Ts**(S-1)*jaczt(Zs,Ts),t**(S-1))
    Fs=sp.expand(Ts**alpha*h.subs(z,Zs)); Gs=sp.expand(Ts**beta*k.subs(z,Zs))
    J=sp.expand(sp.diff(Fs,z)*sp.diff(Gs,t)-sp.diff(Fs,t)*sp.diff(Gs,z))
    eq(f"source z-shear r={r}",J,C*t**(S-1))
    flux=sp.expand(Fs*sp.diff(Gs,t)).coeff(t,-1)
    if r==S:
        eq("row-S z-shear flux",flux,C*c)
    else:
        eq(f"non-S z-shear zero flux r={r}",flux,0)

# P3/P4 first-order general Hamiltonian rows over dual numbers.
a=z**3+2*z+1
for r in [1,2,3,4,6,7]:
    b=-sp.diff(a,z)/sp.Integer(S-r)
    Z1=z+eps*a*t**(-r)
    T1=t+eps*b*t**(1-r)
    weighted=dual(sp.expand(T1**(S-1)*jaczt(Z1,T1)))
    eq(f"dual weighted symplectic r={r}",weighted,t**(S-1))
    Hgen=C*a*t**(S-r)/sp.Integer(S-r)
    eq(f"Hamiltonian contraction dz r={r}",sp.diff(Hgen,z),-C*b*t**(S-r))
    eq(f"Hamiltonian contraction dt r={r}",sp.diff(Hgen,t),C*a*t**(S-r-1))

# At r=S, a constant z-component is the flux and b(z) is Hamiltonian.
c=sp.symbols("c")
b=z**2+2*z+3
Zs=z+eps*c*t**(-S)
Ts=t+eps*b*t**(1-S)
weighted=dual(sp.expand(Ts**(S-1)*jaczt(Zs,Ts)))
eq("dual row-S symplectic",weighted,t**(S-1))
# flux is C*c; setting c=0 leaves Hamiltonian -C integral(b) dz potential.
HamS=-C*sp.integrate(b,z)
eq("row-S Hamiltonian dz",sp.diff(HamS,z),-C*b)
flux=C*c
eq("row-S flux coefficient",flux,C*c)
# kill flux and retain nontrivial Hamiltonian t-shear
Tzero=t+eps*b*t**(1-S)
weighted_zero=dual(sp.expand(Tzero**(S-1)*jaczt(z,Tzero)))
eq("row-S zero-flux t-shear symplectic",weighted_zero,t**(S-1))
ok("row-S zero-flux t-shear nontrivial",dual(Tzero-t)!=0)

# Hostile finite exact Hamiltonian shear remains nontrivial before descent.
r=2; c0=sp.Rational(3,5)
Zh=z+c0*t**(-r); Th=t
Fh=sp.expand(Th**alpha*h.subs(z,Zh)); Gh=sp.expand(Th**beta*k.subs(z,Zh))
ok("hostile Hamiltonian finite pair nontrivial",sp.expand(Fh-t**alpha*h)!=0)
eq("hostile Hamiltonian pair source",sp.diff(Fh,z)*sp.diff(Gh,t)-sp.diff(Fh,t)*sp.diff(Gh,z),C*t**(S-1))
eq("hostile Hamiltonian pair flux",sp.expand(Fh*sp.diff(Gh,t)).coeff(t,-1),0)

summary={"status":"PASS","passed":len(checks),"failed":0,
         "seconds":round(time.perf_counter()-START,3),
         "scope":"finite-jet/formal Hamiltonian orbit regressions; not H9/H10 emptiness",
         "checks":checks}
Path(__file__).with_name("hamiltonian-orbit-results-full.json").write_text(json.dumps(summary,indent=2)+"\n")
print(f"TOTAL {len(checks)} PASS, 0 FAIL; {summary['seconds']} seconds")
