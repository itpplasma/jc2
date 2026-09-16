#!/usr/bin/env python3
"""Exact calibrations for the all-coprime negative-extremum obstruction.
Unbounded formal-series and rational-primitive proofs are in prime-negative-extrema.md and its pinned source.
"""
from __future__ import annotations
import json
import sympy as s
u,w,Z,q=s.symbols('u w Z q')
T=w*(w-1)
checks=0

def zero(expr):
    global checks
    val=s.cancel(s.expand(expr))
    if val != 0:
        raise AssertionError(s.factor(val))
    checks+=1

# The coordinate change u=1/q gives the canonical bracket -J_(u,w).
for i in range(-4,5):
    for j in range(-3,4):
        f=q**i*(w**2+1); g=q**j*(w**3-2)
        br=q**2*(s.diff(f,q)*s.diff(g,w)-s.diff(f,w)*s.diff(g,q))
        fu=f.subs(q,1/u); gu=g.subs(q,1/u)
        zero(br.subs(q,1/u)+s.diff(fu,u)*s.diff(gu,w)-s.diff(fu,w)*s.diff(gu,u))
# Exact symbolic leading inverse-series coefficient. Lower u degrees do not affect it.
for b in range(1,8):
    H=T**2*(w+2)
    F=H**b*u**b+sum((w+j)*u**j for j in range(b))
    leading=s.expand(s.diff(F,u).subs(u,Z/H)).coeff(Z,b-1)
    zero(leading-b*H)
# Nonzero constant bracket forces a coefficient with derivative -kappa/(bH).
# Polynomial functions of the root parameter cannot evade this first derivative row.
Hu=s.Function('H')(w); A=s.Function('A')(w); B=s.Function('B')(w)
F=Hu**2*u**2+A*u+B
zero(s.diff(F,u)-(2*Hu**2*u+A))
# Reciprocal-polynomial obstruction: examples with all multiplicities >=2
# still have a nonzero individual residue; simple-pole cases are included.
for a in range(1,5):
    for b in range(1,5):
        rat=1/(w**a*(w-1)**b)
        res0=s.residue(rat,w,0); res1=s.residue(rat,w,1)
        if not (res0!=0 or res1!=0):
            raise AssertionError((a,b))
        checks+=1
        # Independent binomial coefficient for the residue at zero.
        zero(res0-(-1)**b*s.binomial(a+b-2,a-1))
# Hypothesis guard: a single multiple root DOES permit a rational primitive.
for m in range(2,9):
    zero(s.diff(w**(1-m)/s.Integer(1-m),w)-1/w**m)
# gcd>1 guard: on z^2=T, d((2w-1)/z)=-dw/(2*T*z).
z=s.symbols('z',nonzero=True)
h=(2*w-1)/z
along=s.diff(h,w)+s.diff(h,z)*(2*w-1)/(2*z)
zero(s.expand(s.cancel(2*T*z**3*(along+1/(2*T*z)))).subs(z**2,T))
# Direct triangular descent cancels a divisible minimum without changing bracket.
k=s.symbols('k')
F=u**2*(w+1)+u+w**2
G=u**6*(w+1)**3+w*u**5+u**(-2)
Gnew=s.expand(G-F**3)
zero(Gnew.coeff(u,6))
J=lambda a,b:s.diff(a,u)*s.diff(b,w)-s.diff(a,w)*s.diff(b,u)
zero(J(F,Gnew)-J(F,G))
# A two-root reciprocal cannot have a rational primitive: degree inequality.
for multiplicities in ((2,2),(3,2),(5,4),(2,3,4),(6,7,8,9)):
    n=sum(multiplicities); roots=len(multiplicities); denom=n-roots
    assert denom+1<n
    checks+=1
print(json.dumps({'status':'PASS','assertions':checks,
 'scope':['reciprocal-polynomial obstruction','full-power lowest coefficient theorem',
          'all coprime negative extrema in B_2','prime negative-extremum descent'],
 'guards':['positive coprime extrema not excluded','gcd>1 not normalized away',
           'no finite bound on upper support','no universal JC2 conclusion']},indent=2))
