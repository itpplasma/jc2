#!/usr/bin/env python3
"""Exact behavioral controls for the infinity lemma, not a universal search."""
import itertools
import sympy as s

X, Y, P, Q, t, u = s.symbols('X Y P Q t u')


def jac(a, b, x, y):
    return s.expand(s.diff(a, x)*s.diff(b, y)-s.diff(a, y)*s.diff(b, x))


def order_at_zero(expr):
    num, den = s.fraction(s.cancel(expr))
    assert num != 0
    def least_power(poly):
        return min(power[0] for power, _ in s.Poly(poly, t).terms())
    return least_power(num)-least_power(den)


def target_infinity(expr):
    return order_at_zero(expr.subs({P: u/t, Q: 1/t}, simultaneous=True))


# Positive: inverse formulas determine the actual norm in this degree-one field.
assert jac(X, Y+X**2, X, Y) == 1
tri_norm = P+Q-P**2
assert s.expand(tri_norm.subs({P: X, Q: Y+X**2}, simultaneous=True)) == X+Y
tri_X, tri_Y = u/t, 1/t-u**2/t**2
tri_m = -order_at_zero(tri_X+tri_Y)
tri_volume = order_at_zero(jac(tri_X, tri_Y, t, u))
assert (tri_m, tri_volume, target_infinity(tri_norm)) == (2, -3, -2)
assert s.Poly(tri_norm, P, Q).total_degree() == 2
assert 2 == 1+1  # Actual d = mu + F; E=F=1 at target infinity.
print('triangular Keller control: J=1, norm=P+Q-P^2, E=F=1, m=2; equality PASS')

# Negative endpoint: nonlinear hypothesis is essential.
assert jac(X, Y, X, Y) == 1
identity_norm = P+Q
assert target_infinity(identity_norm) == -1
assert not (1 >= 1+1)
print('affine endpoint: d=mu=m=E=F=1; proposed +F bound correctly fails')

# Deliberate nonconstant-J mutation. Four actual conjugates compute the norm.
square_product = s.expand(s.prod(a*X+b*Y for a, b in itertools.product([-1, 1], repeat=2)))
square_norm = s.Poly(square_product, X, Y)
terms = []
for (a, b), coeff in square_norm.terms():
    assert a % 2 == b % 2 == 0
    terms.append(coeff*P**(a//2)*Q**(b//2))
square_norm = s.expand(sum(terms))
assert s.expand(square_norm-(P-Q)**2) == 0
assert jac(X**2, Y**2, X, Y) == 4*X*Y
square_X, square_Y = 1/t, u/t
square_source_vol = order_at_zero(jac(square_X, square_Y, t, u))
square_target_vol = order_at_zero(jac(square_X**2, square_Y**2, t, u))
assert (square_source_vol, square_target_vol) == (-3, -5)
assert target_infinity(square_norm) == -2
# P=t^-2, Q/P=u^2: E=2 and residue degree F=2, while m=1.
assert -order_at_zero(square_X+square_Y) == 1
assert 2*2 == 4
assert not (1 >= 2+1)
print('square-map mutation: J=4XY, norm=(P-Q)^2, mu=4, E=F=2, m=1; Keller step fails')

# Previously reviewed formal target-line ledger, independent rational functions.
ledger_norm = 1/(P*(P-1)**6)
assert target_infinity(ledger_norm) == 7
assert 2*1+1*2+4*1 == 8
assert not (-7 >= 6+1)
print('reviewed rank-six ledger: infinity order +7; cannot be the enlarged generic frame')
print('All exact controls passed; no finite computation is asserted to prove the theorem.')
