#!/usr/bin/env python3
"""Exact finite-symmetry controls; no hypothetical Keller pair is constructed."""
import sympy as S
x,y,u,c=S.symbols('x y u c')
def eq(a,b):
 assert S.simplify(S.expand(a-b))==0,(a,b)
def pull(f,xx,yy):
 return f.subs({x:xx,y:yy},simultaneous=True)

# A finite rational symmetry can move the retained x=0 valuation to a pole
# of y. Compute actual compositions and functions distinguishing its orbit.
for t,a in [(2,S.Integer(-1)),(3,(-1+S.sqrt(3)*S.I)/2),(4,S.I)]:
 k=t; b=S.Rational(3,2)
 yy=a**(-1)*y+b*(a**(-k)-a**(-1))*x**(-k)
 orbit=[y]
 for j in range(1,t+1):
  orbit.append(pull(orbit[-1],a*x,yy))
  expected=a**(-j)*y+b*(a**(-j*k)-a**(-j))*x**(-k)
  eq(orbit[-1],expected)
 eq(orbit[-1],y)
 for j in range(1,t):
  assert S.simplify(x**k*orbit[j]).subs(x,0)!=0
  separator=x**k*y-b*(1-a**(-j))
  for ell in range(t):
   value=pull(separator,a**ell*x,orbit[ell])
   if ell==j:
    eq(value,a**(-j)*x**k*y)
   else:
    assert S.simplify(value).subs(x,0)!=0

# Deliberately weaker invariance control: both polynomials are invariant and
# the Jacobian is a unit along x=0, yet is not a global Keller constant.
xx=-x; yy=-y+x**(-2)
P=y-x**2*y**2
Q=x-2*x**3*y
for f in (P,Q): eq(pull(f,xx,yy),f)
J=S.diff(P,x)*S.diff(Q,y)-S.diff(P,y)*S.diff(Q,x)
eq(J,-1+8*x**2*P)
assert J.subs(x,0)==-1
assert S.Poly(J,x,y).total_degree()>0

# Direct full-form residue calculation; no truncation or specialized c.
b1,b2,b4=S.symbols('b1 b2 b4')
q,e=2,2
sx=u**(-q); sy=u**(q+e)*c-b1*u**3-b2*u**2-b4
res=S.expand(sx*S.diff(sy,u)).coeff(u,-1)
eq(res,-q*b2)

# An arbitrary-frame commuting chart symmetry with q<e has the predicted
# Laurent pole on the retained line; this chart is only an algebra control.
a=(-1+S.sqrt(3)*S.I)/2
sx=u**(-2); sy=u**5*c-u**4
Hsy=sy.subs(u,a*u)
eq(Hsy-a**(-1)*sy,(a**(-1)-a)*u**4)
eq((a**(-1)-a)*u**4,(a**(-1)-a)*sx**(-2))
print('PASS: exact finite compositions and retained-line valuation orbit separators for t=2,3,4.')
print('PASS: invariant non-Keller mutation, complete-form residue, and q<e Laurent-pole control.')
