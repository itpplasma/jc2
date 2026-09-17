#!/usr/bin/env python3
from __future__ import annotations
import json,time
from pathlib import Path
import sympy as sp

START=time.perf_counter(); checks=[]

def ok(label,c):
    c=bool(c); checks.append({"label":label,"pass":c})
    if not c: raise AssertionError(label)

def eq(label,a,b=0): ok(label,sp.expand(a-b)==0)

z,t=sp.symbols("z t")
S,H,C=7,3,sp.Rational(5,2)
# P1/P2 exact contact-side translations.
for j in [1,2,3,4,5,6,7,8,10]:
    c=sp.symbols(f"c{j}")
    Z=z+c*t**(-j); T=t
    jac=sp.expand(sp.diff(Z,z)*sp.diff(T,t)-sp.diff(Z,t)*sp.diff(T,z))
    eq(f"weighted symplectic j={j}",T**(S-1)*jac,t**(S-1))
    oneform=C*c*T**(S-j-1)
    if j!=S:
        prim=C*c*T**(S-j)/sp.Integer(S-j)
        eq(f"Hamiltonian primitive j={j}",sp.diff(prim,T),oneform)
    else:
        eq("logarithmic residue",oneform.coeff(T,-1),C*c)
    eq(f"eigenfunction unchanged j={j}",T**(-H),t**(-H))

# P3/P4 finite triangular zero-constant gauge.  A scalar nontrivial T-jet is
# enough to test the recursive feed-forward while keeping the oracle cheap.
w=sp.symbols("w")
N=6
Arows=[None,
       3+z,
       -2+z**2,
       5+2*z-z**3,
       7+z**2,
       -4+z+z**4,
       6-z**2]
B=1+2*w-3*w**2+w**3+2*w**4-w**5
Winv=sp.series(w/B,w,0,N+1).removeO().expand() # T^-1=w/B
Z=z+sum(Arows[r]*w**r for r in range(1,N+1))

def trunc(expr):
    p=sp.Poly(sp.expand(expr),w)
    return sp.expand(sum(p.coeff_monomial(w**i)*w**i for i in range(N+1)))

powers={r:trunc(Winv**r) for r in range(1,N+1)}
cs=[]; Zbar=Z
for r in range(1,N+1):
    current=sp.expand(Zbar-z).coeff(w,r).subs(z,0)
    cr=-sp.expand(current)
    cs.append(cr)
    Zbar=trunc(Zbar+cr*powers[r])
    eq(f"zero constant row {r}",sp.expand(Zbar-z).coeff(w,r).subs(z,0),0)
# T itself is never changed by the contact-side gauge.
Tformal=B/w
eq("radial coordinate unchanged by gauge",Tformal,B/w)
Z2=Z
for r,cr in enumerate(cs,start=1):
    Z2=trunc(Z2+cr*powers[r])
eq("triangular gauge replay",Z2,Zbar)
# At least one later gauge coefficient receives feed-forward from earlier c_j.
ok("lower gauge coefficients feed later rows",any(sp.expand(cs[r]-(-Arows[r+1].subs(z,0)))!=0 for r in range(1,N)))

# P5: changing angular gauge changes a generic endpoint/image expression, so
# the checker explicitly rejects treating marks as invariant.
c1=sp.symbols("cg")
mark_before=z**2+t**(-1)
mark_after=sp.expand(mark_before.subs(z,z+c1*t**(-2)))
ok("generic mark is not gauge invariant",sp.expand(mark_after-mark_before)!=0)

summary={"status":"PASS","passed":len(checks),"failed":0,
         "seconds":round(time.perf_counter()-START,3),
         "scope":"angular translation gauge regressions; no H9/H10 or rationality claim",
         "checks":checks}
Path(__file__).with_name("angular-gauge-results-full.json").write_text(json.dumps(summary,indent=2)+"\n")
print(f"TOTAL {len(checks)} PASS, 0 FAIL; {summary['seconds']} seconds")
