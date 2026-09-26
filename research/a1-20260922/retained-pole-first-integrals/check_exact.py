#!/usr/bin/env python3
"""Exact original-plane replay; the all-mate quantifier is proved in proof.md."""
import sympy as sp

s, t, x, y, u, c, eps, U, K = sp.symbols("s t x y u c eps U K")
checks = 0


def equal(actual, expected=0):
    global checks
    assert sp.cancel(actual - expected) == 0, (actual, expected)
    checks += 1


def different(actual, expected=0):
    global checks
    assert sp.cancel(actual - expected) != 0, (actual, expected)
    checks += 1


def jac(f, g, first=s, second=t):
    return sp.cancel(
        sp.diff(f, first) * sp.diff(g, second)
        - sp.diff(f, second) * sp.diff(g, first)
    )


def order(expression):
    numerator, denominator = sp.fraction(sp.cancel(expression))
    numerator = sp.Poly(numerator, eps)
    denominator = sp.Poly(denominator, eps)
    assert not numerator.is_zero
    return min(m[0] for m in numerator.monoms()) - min(
        m[0] for m in denominator.monoms()
    )


k = 1 + s**2 * t
b = 3 * k - 2
P = s * k * b
Q0 = t / b**2
v = k**2 * (k - 1)
a = -sp.Rational(4, 27)
Q1 = (3 * k + 1) / (27 * s**2 * k**2)

# Differentiate in the literal source coordinates, not in an assumed model.
equal(jac(P, Q0), 1)
equal(jac(P, Q1), 1)
equal(Q1 - Q0, -a / P**2)
equal(jac(P, v), P**2)
equal(jac(P, k), s**2 * k * b)
equal(Q0 * P**2, v)

# The proposed generic field coordinates have an actual rational inverse.
pK = K * (3 * K - 2)
inverse = {s: U / pK, t: (K - 1) * pK**2 / U**2}
equal(P.subs(inverse, simultaneous=True), U)
equal(k.subs(inverse, simultaneous=True), K)
equal((U / pK).subs({U: P, K: k}, simultaneous=True), s)
equal(
    ((K - 1) * pK**2 / U**2).subs({U: P, K: k}, simultaneous=True),
    t,
)

# Exhaust the two cases P_t=0; no point can be critical for P.
equal(sp.diff(P, t), s**3 * (6 * k - 2))
equal(sp.diff(P, s).subs(s, 0), 1)
equal(sp.diff(P, s).subs(t, -sp.Rational(2, 3) / s**2), -sp.Rational(1, 3))

# Local transverse substitutions independently read the three retained primes.
charts = (
    {s: eps},
    {t: (eps - 1) / s**2},
    {t: (eps - 1) / (3 * s**2)},
)
orders0, orders1 = [], []
for chart in charts:
    equal(order(P.subs(chart)), 1)
    orders0.append(order(Q0.subs(chart)))
    orders1.append(order(Q1.subs(chart)))
    equal(order((1 / P).subs(chart)), -1)
    equal(order((1 / P**2).subs(chart)), -2)
assert orders0 == [0, 0, -2], orders0
assert orders1 == [-2, -2, 0], orders1
checks += 2
equal((P**2 * Q0).subs(t, -sp.Rational(1, 3) / s**2), a)

# Regularization of the order-two primitive after exactly P^2, not P.
assert sp.cancel(P**2 * Q0).is_polynomial(s, t)
assert not sp.cancel(P * Q0).is_polynomial(s, t)
checks += 2

# Positive control: a source pole can disappear without ramification.
coordinate_mate = y + 1 / x
equal(jac(x, coordinate_mate, x, y), 1)
equal(coordinate_mate - 1 / x, y)
equal(jac(x, coordinate_mate - 1 / x, x, y), 1)

# A correction depending on the wrong variable fails the exact-J condition.
different(jac(P, Q0 + 1 / b), 1)

# Generic boundary regularity does not imply regularity near the whole M.
A = c * (3 * c * u - 2)
B = u**2 * (c * u - 1) / (3 * c * u - 2)**2
equal(jac(A, B, c, u), u)
equal(jac(A, B + 1 / A, c, u), u)
equal(B.subs(u, 0), 0)
equal((B + 1 / A).subs(u, 0), -1 / (2 * c))
equal(order((B + 1 / A).subs(u, 0).subs(c, eps)), -1)
equal((B - a / A**2).subs(u, 0), 1 / (27 * c**2))

print(f"PASS: {checks} exact checks; SymPy {sp.__version__}")
print(f"Q0 orders at (s,k,b): {orders0}; corrected Q1 orders: {orders1}")
print("All-rational-mate scope comes from the field proof, not finite replay.")
