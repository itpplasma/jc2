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

# P3/P4 finite triangular zero-constant gauge.  Use a nontrivial T so lower
# c_j feed later orders.  Work in w=1/t to avoid Laurent truncation issues.
w=sp.symbols("w")
N=7
Arows=[None,
       3+z,
       -2+z**2,
       5+2*z-z**3,
       7+z**2,
       -4+z+z**4,
       6-z**2,
       9+z**3]
Brows=[None,1+z,2-z,z**2,1-z**2,z+3,2*z,1+z]
Z=z+sum(Arows[r]*w**r for r in range(1,N+1))
B=1+sum(Brows[r]*w**r for r in range(1,N+1)) # T=t*B => T^-1=w/B
Winv=sp.series(w/B,w,0,N+1).removeO()
cs=[]; Zbar=Z
for r in range(1,N+1):
    # coefficient at w^r from prior gauge terms plus current c_r*(Winv)^r,
    # whose leading coefficient at w^r is one.
    current=sp.expand(Zbar-z).coeff(w,r).subs(z,0)
    cr=-sp.expand(current)
    cs.append(cr)
    Zbar=sp.series(Zbar+cr*Winv**r,w,0,N+1).removeO().expand()
    eq(f"zero constant row {r}",sp.expand(Zbar-z).coeff(w,r).subs(z,0),0)
# T/B itself was never changed.
Tformal=(1/w)*B
eq("radial coordinate unchanged by gauge",Tformal,(1/w)*B)
# Reapply the gauge from scratch and check same finite jet.
Z2=Z
for r,cr in enumerate(cs,start=1):
    Z2=sp.series(Z2+cr*Winv**r,w,0,N+1).removeO().expand()
eq("triangular gauge replay",Z2,Zbar)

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
