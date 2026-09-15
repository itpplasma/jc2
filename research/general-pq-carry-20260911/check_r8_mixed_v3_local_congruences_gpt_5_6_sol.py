#!/usr/bin/env python3
"""Symbolic companion for the v=3 congruences in the next pole band."""
import sympy as sp

COUNT=0
def ck(name,e):
    global COUNT
    e=sp.factor(sp.cancel(e))
    if e!=0:
        raise AssertionError(f"{name}: {e}")
    COUNT+=1

y,k,th,gam,de=sp.symbols('y k th gam de', nonzero=True)
s=2*k-2
H=y-1
M=gam+th*y
M1=gam+th
L0=th*(2*th-1)
K=(L0*y**3
   +(2*de*th+2*gam*th-3*gam-4*k*th-2*th**2+2*th)*y**2
   +(2*de*gam-4*gam*k-2*gam*th+6*gam+4*k*th-th)*y
   +gam*(4*k-3))

S1=M1/de
V1=sp.factor(K.subs(y,1)/L0)
qp1=sp.factor(S1*V1)
b=sp.factor(-sp.Rational(3,2)*de*qp1**2)
ck('K1',K.subs(y,1)-2*de*M1)
ck('V1',V1-2*de*M1/L0)
ck('qprime-contact',qp1-2*M1**2/L0)
ck('b-contact',b+6*de*M1**4/L0**2)

# Simple-A root alpha.  Start from the R6 residue equality
# alpha^s K/(H^4 S') = -3 alpha q'^2/b,
# q'=alpha^k H S' K/L0, and H^2 S'=alpha^s M.
a,Da,Sa,Spa,Ka,Kpa=sp.symbols('a Da Sa Spa Ka Kpa', nonzero=True)
Ha=a-1
Ma=gam+th*a
lhs=a**s*Ka/(Ha**4*Spa)
qpa=a**k*Ha*Spa*Ka/L0
rhs=-3*a*qpa**2/b
cleared=sp.factor((lhs-rhs)*b*Ha**4*Spa/a**s)
expected=sp.factor(b*Ka+3*a**3*Ha**6*Spa**3*Ka**2/L0**2)
ck('simpleA-clear',cleared-expected)
# Expand before substituting Spa^3: the factorized expression may hide the
# literal H^6*Spa^3 subexpression from SymPy's structural substitution.
reduced=sp.expand(expected).subs(Spa**3,a**(3*s)*Ma**3/Ha**6)
ck('simpleA-divideK',sp.factor(reduced/Ka)-(b+3*a**(3*s+3)*Ma**3*Ka/L0**2))
ck('simpleA-eliminate-b',
   (b*L0**2+3*a**(3*s+3)*Ma**3*Ka)/3
   -(a**(3*s+3)*Ma**3*Ka-2*de*M1**4))

# Regular v=3 root beta.  R6 leading coefficient:
# beta^s K'/(H^4 S) = -R q'^2/(2 b beta),
# R=D/(H^2 S), q'=beta^k H S K'/L0.
beta,Db,Sb,Kpb=sp.symbols('beta Db Sb Kpb', nonzero=True)
Hb=beta-1
lhs2=beta**s*Kpb/(Hb**4*Sb)
qpb=beta**k*Hb*Sb*Kpb/L0
rhs2=-(Db/(Hb**2*Sb))*qpb**2/(2*b*beta)
cleared2=sp.factor((lhs2-rhs2)*2*b*Hb**4*Sb/(beta**s*Kpb))
ck('regular-clear',cleared2-(2*b+Db*beta*Hb**4*Sb**2*Kpb/L0**2))
ck('regular-eliminate-b',
   (2*b*L0**2+Db*beta*Hb**4*Sb**2*Kpb)
   -(Db*beta*Hb**4*Sb**2*Kpb-12*de*M1**4))

print(f'{COUNT} PASS, 0 FAIL')
print('Scope: algebraic reductions of imported local leading coefficients; no emptiness claim.')
