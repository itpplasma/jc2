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

z,t,w=sp.symbols("z t w")
m,n,D=2,3,2
alpha,beta=m*D,n*D
h=z**2+1; k=z**3+sp.Rational(3,2)*z
# Bezout exponents -1*2 + 1*3 = 1
a,b=-1,1
R0=sp.cancel(h**a*k**b); psi=sp.cancel(k**m/h**n)
# A nontrivial finite jet straightening.
Z=z+(z+1)*w+(z**2-2)*w**2
B=1+(1-z)*w+(z**2+z)*w**2
# T=t*B after w=1/t.  Algebraic invariant identities are checked before substitution.
TT=sp.symbols("TT", nonzero=True)
ZZ=sp.symbols("ZZ")
hZ=ZZ**2+1; kZ=ZZ**3+sp.Rational(3,2)*ZZ
F=TT**alpha*hZ; G=TT**beta*kZ
zeta=sp.cancel(G**m/F**n)
r=sp.cancel(F**a*G**b)
eq("zeta cancels radial coordinate",zeta,sp.cancel(kZ**m/hZ**n))
eq("r has exactly D radial power",r,sp.cancel(TT**D*(hZ**a*kZ**b)))
eq("Theta equation",sp.cancel(TT**(-D)),sp.cancel((hZ**a*kZ**b)/r))

# P2: compute target Euler field in contact coordinates from the exact inverse Jacobian.
FZ,FT=sp.diff(F,ZZ),sp.diff(F,TT)
GZ,GT=sp.diff(G,ZZ),sp.diff(G,TT)
J=sp.factor(FZ*GT-FT*GZ)
C0=sp.factor(n*sp.diff(h,z)*k-m*h*sp.diff(k,z))
C=D*C0
eq("contact Jacobian",J,C*TT**(alpha+beta-1))
# partial_F and partial_G on Z,T
pF_Z=sp.cancel(GT/J); pF_T=sp.cancel(-GZ/J)
pG_Z=sp.cancel(-FT/J); pG_T=sp.cancel(FZ/J)
VZ=sp.cancel(m*F*pF_Z+n*G*pG_Z)
VT=sp.cancel(m*F*pF_T+n*G*pG_T)
eq("Euler kills Z",VZ,0)
eq("Euler scales T",VT,TT/D)
H=5
Yhat=TT**(-H)
VY=sp.cancel(sp.diff(Yhat,TT)*VT)
eq("straightening inverse power is eigenfunction",VY,-sp.Rational(H,D)*Yhat)

# P4: exact deck formula, legal high centre, Hdeck=2 and xi=-1.
Hdeck,Rdeck=2,5
A=1+2*t**6+3*t**7+5*t**10
x0=sp.expand(A+z*t**Rdeck)
xi=-1
zdeck=sp.expand(xi**(-Rdeck)*z+xi**(-Rdeck)*(A-A.subs(t,xi*t))*t**(-Rdeck))
tdeck=xi*t
xdeck=sp.expand(A.subs(t,tdeck)+zdeck*tdeck**Rdeck)
eq("deck substitution fixes x",xdeck,x0)
eq("deck substitution fixes y",tdeck**(-Hdeck),t**(-Hdeck))
# Odd exponent 7 moves the finite-z valuation by a positive t^2 term; even exponents cancel.
shift=sp.expand(zdeck-xi**(-Rdeck)*z)
eq("deck positive movement coefficient",shift.coeff(t,2),xi**(-Rdeck)*3*(1-xi**7))
eq("deck invariant exponent 6 cancels",shift.coeff(t,1),0)

# A centre with only H-divisible exponents gives no high positive deck shift for xi=-1.
Aeven=1+2*t**6+5*t**10
zeven=sp.expand(xi**(-Rdeck)*z+xi**(-Rdeck)*(Aeven-Aeven.subs(t,xi*t))*t**(-Rdeck))
eq("H-divisible centre no deck shift",zeven,xi**(-Rdeck)*z)

summary={"status":"PASS","passed":len(checks),"failed":0,
         "seconds":round(time.perf_counter()-START,3),
         "scope":"straightening/eigenfunction/deck identities; no rational-globalization claim",
         "checks":checks}
Path(__file__).with_name("eigenfunction-bridge-results-full.json").write_text(json.dumps(summary,indent=2)+"\n")
print(f"TOTAL {len(checks)} PASS, 0 FAIL; {summary['seconds']} seconds")
