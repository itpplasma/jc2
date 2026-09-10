#!/usr/bin/env python3
"""Universal symbolic replay of the overlap quotient and its obstruction.

Requires SymPy. No sampling, coefficient localization other than a_5 != 0,
or external copied implementation is used. This is self-audit, not review.
"""
import hashlib
import json
from pathlib import Path
import sympy as s

X,Z=s.symbols('X Z')
u,v,w,b,c,d,m1,m2,m3=s.symbols('u v w b c d m1 m2 m3')
A0=-s.Rational(9,20)/u
B0=-s.Rational(4,5)*v/u
C0=-s.Rational(6,5)*m1/u
Z0=-s.Rational(6,5)/u
E=A0*X**2+B0*X+C0+Z0*Z
F2=s.Rational(2,3)*v*E+s.Rational(1,2)*w*X+m2+s.Rational(3,4)*X*E+s.Rational(2,9)*b*X**2
F3=s.Rational(1,2)*w*E+s.Rational(1,3)*d*X+m3+s.Rational(3,8)*E**2+s.Rational(4,9)*b*X*E+s.Rational(7,72)*c*X**2
f=s.expand(F2.subs(Z,0))
g1=s.expand(s.diff(F2,Z))
q,rem=s.div(F3,F2,X)
expected=(-81*X+160*b*u-72*v)/(360*u)
assert s.factor(q-expected)==0
assert s.diff(q,Z)==0
assert s.Poly(rem,X).degree()<=2
G=s.Poly(s.expand(F3-q*f-Z*q*(g1+q)),X,Z)
monomials={(2,1),(2,0),(1,1),(1,0),(0,2),(0,1),(0,0)}
assert set(G.monoms())<=monomials
assert s.factor(G.coeff_monomial(X**2*Z)-s.Rational(243,1600)/u**2)==0
assert s.factor(G.coeff_monomial(X**2*Z)-s.Rational(3,4)*A0**2)==0
assert s.factor(G.coeff_monomial(Z**2)-s.Rational(27,50)/u**2)==0
# Independent all-column compiler in formal D,L,E, without the handwritten blocks.
D,L,Et=s.symbols('D L Et')
a={r:s.Symbol('a'+str(r).replace('-','m')) for r in range(-5,10)}
a[9]=s.Integer(1)
block={k:s.Integer(0) for k in range(1,5)}
for r in range(-5,10):
    for j in range(5):
        for ul in range(j+1):
            ve=j-ul
            k=5*ul+6*ve-r
            if k in block:
                block[k]+=a[r]*s.binomial(s.Rational(r,6),j)*s.binomial(j,ul)*L**ul*Et**ve
written={
 1:s.Rational(5,6)*a[5]*Et+s.Rational(2,3)*a[4]*L+a[-1]+s.Rational(3,8)*L**2,
 2:s.Rational(2,3)*a[4]*Et+s.Rational(1,2)*a[3]*L+a[-2]+s.Rational(3,4)*L*Et+s.Rational(2,9)*a[8]*L**2,
 3:s.Rational(1,2)*a[3]*Et+s.Rational(1,3)*a[2]*L+a[-3]+s.Rational(3,8)*Et**2+s.Rational(4,9)*a[8]*L*Et+s.Rational(7,72)*a[7]*L**2,
 4:s.Rational(1,3)*a[2]*Et+s.Rational(1,6)*a[1]*L+a[-4]+s.Rational(2,9)*a[8]*Et**2+s.Rational(7,36)*a[7]*L*Et,
}
for k in block:
    assert s.expand(block[k]-written[k])==0
out={'status':'PASS','checks':11,'sympy_version':s.__version__,
     'groups':['universal quotient','remainder support','universal obstruction coefficient','four independently compiled blocks'],
     'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
     'scope':'universal rational-function identities, with only u=a_5 nonzero; not independent review or JC2'}
print(json.dumps(out,sort_keys=True,indent=2))
