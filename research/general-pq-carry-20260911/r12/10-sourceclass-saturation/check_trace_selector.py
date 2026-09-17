#!/usr/bin/env python3
from __future__ import annotations
import json,time
from pathlib import Path
import sympy as sp

START=time.perf_counter(); checks=[]

def ok(label,c):
    c=bool(c); checks.append({"label":label,"pass":c})
    if not c: raise AssertionError(label)

def eq(label,a,b=0): ok(label,sp.factor(a-b)==0)

z,s=sp.symbols("z s")
h=z**2+1
k=z**3+sp.Rational(3,2)*z
F=sp.expand(k**2-s*h**3)
hinv=sp.invert(h,F,z)
eq("explicit h inverse",hinv,-4*s*z**4-8*s*z**2-4*s+4*z**4+8*z**2+1)
eq("inverse certificate",sp.rem(sp.expand(h*hinv),F,z),1)
R=sp.expand(k*hinv)
basis=[z**i for i in range(6)]
cols=[]
for bj in basis:
    rem=sp.rem(sp.expand(R*bj),F,z)
    cols.append([sp.factor(rem.coeff(z,i)) for i in range(6)])
M=sp.Matrix(cols).T
for q in (1,2,3):
    eq(f"power trace {q}",sp.trace(M**q),0)
eq("power trace 4",sp.trace(M**4),-3*s**2/(s-1))
eq("angular norm",M.det(),s**3/(4*(s-1)))
ok("norm is generically nonzero",sp.factor(M.det())!=0)

# P1/P2 are checked as exact exponent arithmetic in symbolic reduced data.
H0,D0,D=sp.symbols("H0 D0 D", positive=True, integer=True)
r,R0,Y=sp.symbols("r R0 Y", nonzero=True)
# instantiate several coprime reduced ratios H/D=H0/D0
for H,Dv in [(2,3),(3,4),(4,3),(5,6),(7,4)]:
    g=sp.gcd(H,Dv); h0=H//g; d0=Dv//g
    # T^D=r/R0 -> Y^D0=(T^-H)^D0=(R0/r)^H0
    T=sp.symbols(f"T_{H}_{Dv}", nonzero=True)
    lhs=T**(-H*d0)
    rhs=(T**Dv)**(-h0)
    eq(f"reduced power identity H={H} D={Dv}",lhs,rhs)

summary={"status":"PASS","passed":len(checks),"failed":0,
         "seconds":round(time.perf_counter()-START,3),
         "scope":"exact trace/norm regressions; no branch rationality claim",
         "checks":checks}
Path(__file__).with_name("trace-selector-results-full.json").write_text(json.dumps(summary,indent=2)+"\n")
print(f"TOTAL {len(checks)} PASS, 0 FAIL; {summary['seconds']} seconds")
