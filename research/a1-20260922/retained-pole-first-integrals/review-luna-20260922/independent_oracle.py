"""Clean-room checks for the fixed-P mate and marked-boundary claims.

This deliberately uses direct source differentiation and local substitutions;
it does not import or replay check_exact.py.
"""
import sympy as sp

s, t, u, c, eps, z = sp.symbols("s t u c eps z")


def J(f, g, x=s, y=t):
    return sp.cancel(sp.diff(f, x) * sp.diff(g, y)
                     - sp.diff(f, y) * sp.diff(g, x))


def ord_eps(expr):
    num, den = sp.fraction(sp.cancel(expr))
    np = sp.Poly(num, eps)
    dp = sp.Poly(den, eps)
    assert not np.is_zero
    return min(m[0] for m in np.monoms()) - min(m[0] for m in dp.monoms())


def is_poly(expr):
    try:
        sp.Poly(sp.cancel(expr), s, t)
        return True
    except sp.PolynomialError:
        return False


k = 1 + s**2 * t
b = 3 * k - 2
P = s * k * b
v = k**2 * (k - 1)
Q = t / b**2
a = -sp.Rational(4, 27)

# Direct source derivatives and the rational primitive.
assert sp.cancel(J(P, Q) - 1) == 0
assert sp.cancel(J(P, v) - P**2) == 0
assert sp.cancel(Q * P**2 - v) == 0

# The three generic fibre components, read with independent transverse charts.
charts = [
    {s: eps},
    {t: (eps - 1) / s**2},
    {t: (eps - 1) / (3 * s**2)},
]
q_orders = [ord_eps(Q.subs(ch, simultaneous=True)) for ch in charts]
assert q_orders == [0, 0, -2]
assert [ord_eps(P.subs(ch, simultaneous=True)) for ch in charts] == [1, 1, 1]
assert sp.cancel((P**2 * Q).subs(t, -sp.Rational(1, 3) / s**2) - a) == 0

# A small all-order multiplier sample: the displayed primitive becomes
# polynomial exactly after the predicted two powers at the retained pole.
for A in (1, z, z * (z - 1), z**2, z**2 * (z + 3), z**4 * (z - 2)):
    A = sp.sympify(A)
    AP = A.subs(z, P)
    assert sp.cancel(J(P, AP * Q) - AP) == 0
    expected_poly = sp.degree(A, z) >= 2 and sp.rem(A, z**2, domain=sp.QQ) == 0
    assert is_poly(AP * Q) == expected_poly, (A, expected_poly)

# The order-two correction moves the principal part to the other components
# without changing the exact Jacobian.
Q_shift = Q - a / P**2
assert sp.cancel(J(P, Q_shift) - 1) == 0
assert [ord_eps(Q_shift.subs(ch, simultaneous=True)) for ch in charts] == [-2, -2, 0]

# Positive pole-transfer control and the marked whole-boundary test.
x, y = sp.symbols("x y")
assert sp.cancel(J(x, y + 1 / x, x, y) - 1) == 0
assert sp.cancel((y + 1 / x) - 1 / x - y) == 0

chart_P = c * (3 * c * u - 2)
chart_Q = u**2 * (c * u - 1) / (3 * c * u - 2)**2
assert sp.cancel(J(chart_P, chart_Q, c, u) - u) == 0
assert sp.cancel(chart_Q.subs(u, 0)) == 0
assert sp.cancel(chart_P.subs(u, 0) + 2 * c) == 0
assert sp.cancel((chart_Q + 1 / chart_P).subs(u, 0) + 1 / (2 * c)) == 0
assert ord_eps((chart_Q + 1 / chart_P).subs(u, 0).subs(c, eps)) == -1

print("PASS-CLEAN-ROOM: direct derivatives, three valuations, multiplier sample, controls")
print("Q orders on (s,k,b):", q_orders)
