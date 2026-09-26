#!/usr/bin/env python3
"""Exact checks for q=2 pure-beta membership/bracket convolution.

Corroboration only; the markdown file contains the universal proof.
"""
from __future__ import annotations
import json, math
import sympy as s

X,Y,z=s.symbols('X Y z')
checks=[]
def zero(name,e):
    e=s.factor(s.cancel(s.expand(e)))
    if e!=0: raise AssertionError((name,e))
    checks.append(name)
def av(n): return max(math.ceil(n/2),0)
def bv(n): return 2*av(n)-n

# Generic source bracket formula.
a,b,c,d=s.symbols('a b c d', integer=True)
nu,mu=s.symbols('nu mu')
f=s.Function('f')(z); g=s.Function('g')(z)
# independent derivative-symbol derivation avoids substituting z=XY^2 too early
ff,fp,gg,gp=s.symbols('ff fp gg gp')
raw=(a*ff+z*fp)*(d*gg+2*z*gp)-(b*ff+2*z*fp)*(c*gg+z*gp)
want=(a*d-b*c)*ff*gg+z*((2*a-b)*ff*gp-(2*c-d)*fp*gg)
zero('generic bracket operator',raw-want)

# Canonical weights and monomial reconstruction.
for n in range(-8,10):
    A=av(n); B=bv(n)
    assert 2*A-B==n and A>=0 and B>=0
    checks.append(f'weight canonical {n}')
    for ell in range(5):
        zero(f'weight monomial {n},{ell}',
             X**(A+ell)*Y**(B+2*ell)-X**A*Y**B*(X*Y**2)**ell)

# Direct source differentiation for many canonical weight pairs and arbitrary test polynomials.
for n in range(-5,7):
  for m in range(-5,7):
    A,B,C,D=av(n),bv(n),av(m),bv(m)
    pn=1+2*z+3*z**2
    qm=2-z+5*z**3
    ph=(z-1)**A*pn
    ps=(z-1)**C*qm
    F=X**A*Y**B*ph.subs(z,X*Y**2)
    G=X**C*Y**D*ps.subs(z,X*Y**2)
    br=s.diff(F,X)*s.diff(G,Y)-s.diff(F,Y)*s.diff(G,X)
    op=X**(A+C-1)*Y**(B+D-1)*(
      (A*D-B*C)*ph*ps+z*(n*ph*s.diff(ps,z)-m*s.diff(ph,z)*ps))
    zero(f'pair {n},{m}',br-op.subs(z,X*Y**2))

# Weight-zero endpoint laws: all weights except -1,2 vanish at both endpoints.
def contribution(n,p,q):
    m=1-n
    A,B,C,D=av(n),bv(n),av(m),bv(m)
    ph=(z-1)**A*p
    ps=(z-1)**C*q
    pref=z**(A+C-1)
    return s.expand(pref*((A*D-B*C)*ph*ps+z*(n*ph*s.diff(ps,z)-m*s.diff(ph,z)*ps)))

for n in range(-8,10):
    p=1+2*z+z**2; q=3-z+2*z**2
    h=s.factor(contribution(n,p,q))
    if n not in (-1,2):
        zero(f'endpoint0 vanishing {n}',h.subs(z,0))
        zero(f'endpoint1 vanishing {n}',h.subs(z,1))

p1,p2,q1,q2=s.symbols('p1 p2 q1 q2')
zero('minus1 plus2 at zero',contribution(-1,p1,q2).subs(z,0)-p1*q2)
zero('plus2 minus1 at zero',contribution(2,p2,q1).subs(z,0)+p2*q1)
zero('minus1 plus2 at one',contribution(-1,p1,q2).subs(z,1)+p1*q2)
zero('plus2 minus1 at one',contribution(2,p2,q1).subs(z,1)-p2*q1)

# Homogeneous (-1,2) no-constant formula and top coefficient.
ff=s.Function('ff')(z); gg=s.Function('gg')(z)
expr=contribution(-1,ff,gg)
want=(1-2*z)*ff*gg-z*(z-1)*(ff*s.diff(gg,z)+2*s.diff(ff,z)*gg)
zero('homogeneous complementary formula',expr-want)
for mm in range(5):
  for nn in range(5):
    fp=sum(s.symbols(f'a{mm}_{i}')*z**i for i in range(mm+1))
    gp=sum(s.symbols(f'b{nn}_{i}')*z**i for i in range(nn+1))
    hp=s.Poly(s.expand((1-2*z)*fp*gp-z*(z-1)*(fp*s.diff(gp,z)+2*s.diff(fp,z)*gp)),z)
    lc_f=s.Poly(fp,z).LC(); lc_g=s.Poly(gp,z).LC()
    zero(f'top coefficient {mm},{nn}',hp.coeff_monomial(z**(mm+nn+1))+(2+nn+2*mm)*lc_f*lc_g)

print(json.dumps({'status':'PASS','named_checks_passed':len(checks),'sympy':s.__version__,
                  'scope':'Exact identities and finite calibrations only; universal proof and source interpretation require review.'},indent=2))
