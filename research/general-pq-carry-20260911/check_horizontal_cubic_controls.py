#!/usr/bin/env python3
"""Hostile controls for horizontal cubic exclusion and literal attachment.

These are specified examples, not a universal proof or rank certificate.
Rational mates must not be mistaken for original polynomial Keller pairs.
"""
import sympy as s

x, y, X, w = s.symbols("x y X w")


def jac(P, Q):
    return s.cancel(s.diff(P, x) * s.diff(Q, y)
                    - s.diff(P, y) * s.diff(Q, x))


# Genuine polynomial Keller pairs have a directly known inverse in x.
# Predictions: kappa=-1, b_(1-p)=-y/p; for p>1 a later term is nonzero.
for p in range(1, 6):
    P, Q = x**p + y, x
    assert jac(P, Q) == -1
    inv = s.series((1 - y * w**p)**s.Rational(1, p), w, 0,
                   2*p + 1).removeO() / w
    first = s.expand(inv).coeff(w, p - 1)
    assert first == -y / p
    assert s.diff(first, y) == -s.Rational(1, p)
    if p > 1:
        assert s.expand(inv).coeff(w, 2*p - 1) == (1-p)*y**2/(2*p**2)
print("Polynomial Keller controls: p=1,2,3,4,5; sign, first exponent and retained later term PASS")

# Rational (not polynomial) mates independently realize h=p=2 and h=2<p=4.
# The residues are 1/2,5/2,0, so the zero-multiplicity stratum must survive.
A0 = (y + 5) * (y - 1)**5
R = (y + 5) * (y - 1) * (y - 4) / 27
C = y**3 - s.Rational(15, 2)*y + 20
assert s.cancel(s.diff(R, y) - s.diff(A0, y)*R/(2*A0)) == 1
assert s.expand(R - C/27 + y/2) == 0
assert s.discriminant(C, y) != 0
assert [1 - 1/s.diff(R, y).subs(y, r) for r in (-5, 1, 4)] == [s.Rational(1, 2), s.Rational(5, 2), 0]
for p in (2, 4):
    A = A0**(p//2)
    P = A * x**p
    Q = R / (p*A*x**(p-1))
    assert jac(P, Q) == 1
print("Rational-only squarefree controls: h=p=2, h=2<p=4 and residue zero PASS")

# The tau=0 stratum and a tau!=0 triple cubic remain admitted by the ODE.
for tau in (0, 1):
    R0 = tau*y**3 - y/2
    assert s.cancel(s.diff(R0, y) - 3*R0/y) == 1
print("Triple-cubic differential controls: tau=0 and tau=1 PASS")

# Literal source coefficient extraction, with a nonzero x-leading negative tail.
# This is a polynomial support control and has no claimed Keller mate.
C0 = y**3 - 3*y + 2
D = x*C0 - 2*y + 5
P0 = s.expand(D**2 + x**2*y**2 + x*(y+1) + 7)
A = P0.coeff(x, 2)
normalized = s.expand(P0.subs(y, 1/w)*w**6/x**2)
vertical = s.series(s.sqrt(normalized), w, 0, 9).removeO()*x/w**3
horizontal = s.series(s.sqrt(A.subs(y, 1/w)*w**6), w, 0, 9).removeO()/w**3
coefficient_x = s.expand(vertical).coeff(x, 1)
assert s.expand(coefficient_x - horizontal) == 0
assert s.expand(vertical).coeff(w, 1).coeff(x, 1) == s.Rational(1, 2)
positive_vertical = sum(s.expand(vertical).coeff(w, k)*w**k for k in range(-3, 1))
assert s.expand(positive_vertical - D.subs(y, 1/w)) == 0
print("Literal vertical/horizontal extraction through y^(-5), including a nonzero x*y^(-1) term: PASS")

# Exact birational inverse and every finite nonzero-X rational point of E.
for ex, ey in ((-1, 0), (2, 3), (2, -3)):
    ex, ey = s.Rational(ex), s.Rational(ey)
    a, b, c = -(1+ey)/ex, -(1-ey)/ex, 2/ex
    assert ey**2 == ex**3 + 1
    assert a+b+c == 0 and a*b*c == -2
    assert len({a, b, c}) == 2
print("Elliptic inverse map for all permitted rank-zero points: PASS")
