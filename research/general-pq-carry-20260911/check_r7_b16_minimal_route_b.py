#!/usr/bin/env python3
"""Exact checks for the minimal Route-B B16 contract.

Predictions fixed before execution:
1. For the corrected GGV square with
     q(0)=m, q'(0)=0,
     A(0)=-m^2/4, A'(0)=b, [y^2]A=eta,
   the y^2 and y^3 coefficients are
     -m*(m*eta+3*mu1),  -2*(b*eta-3*mu0).
2. Hence the corrected fifth initial condition m*A''(0)=-6*mu1
   gives mu1=-m*eta/3, while E=0 gives mu0=b*eta/3, without
   dividing by m,b,eta.
3. The target mu0!=0 is therefore exactly the principal open
   b*eta!=0 inside the corrected normalized solution scheme.
4. Saturating by miner c=q(0)=m instead would wrongly delete the m=0
   part of this principal open.

This file checks the algebraic identities only. It does not attempt to
machine-check the quoted GGV implication B=16 => normalized solution with
mu0!=0, nor the already-reviewed small-degree eliminations.
"""
import sympy as s

COUNT = 0

def check(name, cond):
    global COUNT
    if not bool(cond):
        raise AssertionError(name)
    COUNT += 1
    print("PASS", name)

def zero(name, expr):
    check(name, s.expand(expr) == 0)

y = s.symbols("y")
m,b,eta,mu0,mu1 = s.symbols("m b eta mu0 mu1")
q2,q3,q4 = s.symbols("q2 q3 q4")
a3,a4,a5 = s.symbols("a3 a4 a5")

q = m + q2*y**2 + q3*y**3 + q4*y**4
A = -m**2/s.Integer(4) + b*y + eta*y**2 + a3*y**3 + a4*y**4 + a5*y**5
B = m*q/s.Integer(4) - b*y/s.Integer(6)
E = s.expand(
    6*(A-q**2/4+B)**2
    -4*y*A*s.diff(A,y)
    -6*B**2
    +b*y*q**2
    -3*mu1*y**2*q
    +6*mu0*y**3
)

zero("constant row", E.coeff(y,0))
zero("linear row", E.coeff(y,1))
zero("quadratic row", E.coeff(y,2) + m*(m*eta+3*mu1))
zero("cubic row", E.coeff(y,3) + 2*(b*eta-3*mu0))

# Corrected fifth IC, with no division by m.
mu1_corr = -m*eta/s.Integer(3)
zero("corrected IC is m*A''=-6*mu1", m*(2*eta) + 6*mu1_corr)
E_corr = s.expand(E.subs(mu1,mu1_corr))
zero("quadratic row vanishes after corrected IC", E_corr.coeff(y,2))
zero("cubic residue identity", E_corr.coeff(y,3) + 2*(b*eta-3*mu0))
zero("mu0=b*eta/3 kills cubic row",
     E_corr.subs(mu0,b*eta/s.Integer(3)).coeff(y,3))

# The principal-open encoding z*b*eta=1 is exactly inversion of b*eta.
z = s.symbols("z")
zero("principal-open inverse identity",
     s.cancel((z*b*eta-1).subs(z,1/(b*eta))))

# m=0 is compatible with b*eta != 0 at the low-row level, so saturation
# by miner c=m is forbidden. Exhibit a generic symbolic m=0 jet satisfying
# the corrected low rows with mu0=b*eta/3 and mu1=0.
Em0 = s.expand(E.subs({m:0, mu1:0, mu0:b*eta/s.Integer(3)}))
for k in range(4):
    zero(f"m=0 retained low row y^{k}", Em0.coeff(y,k))

# eta=0 forces mu0=0 even when b is nonzero; this is exactly why the
# stronger b-rigidity problem contains a sector irrelevant to B16.
zero("eta=0 forces residue mu0=0",
     (b*eta/s.Integer(3)).subs(eta,0))

# Edge d=0 control quoted in the reviewed ODE audit: q=m, A=-m^2/4.
q0 = m
A0 = -m**2/s.Integer(4)
B0 = m*q0/s.Integer(4) - b*y/s.Integer(6)
E0 = s.factor(
    6*(A0-q0**2/4+B0)**2
    -4*y*A0*s.diff(A0,y)-6*B0**2+b*y*q0**2
    -3*mu1*y**2*q0+6*mu0*y**3
)
zero("d=0 edge formula",
     E0 - y*(2*b*m**2-3*m*mu1*y+6*mu0*y**2))

# Weight bookkeeping in the normalized grading.  The collision wt(m)=wt(eta)
# occurs only at d=2; the residual/B16 hard-core scope below starts at d>=3.
d = s.symbols("d", integer=True, positive=True)
zero("weights: b*eta equals mu0 weight",
     (2*d-1)+(2*d-2)-(4*d-3))
for dv in range(3,21):
    check(f"miner m weight differs from eta at d={dv}", dv != 2*dv-2)

print(f"SUMMARY: {COUNT} PASS, 0 FAIL")
