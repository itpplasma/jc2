#!/usr/bin/env python3
"""Exact scoped controls for packet 06.

This checks the sharp terminal family and the small-ratio quotient filters.
It does not prove the universal local-fibre/Bézout theorem and is not a JC2
certificate.
"""

import sympy as sp


t, W, X, Y, xi, p = sp.symbols("t W X Y xi p")


def order_at_zero(expr, var):
    poly = sp.Poly(sp.expand(expr), var)
    return min(k[0] for k, coeff in poly.terms() if coeff != 0)


checks = []

# Sharp family from packet 06:
#   P=W^2+t^m,
#   Q=(1/m) int_0^W (P-X^2)^(q-1) dX.
# It has J=t^(mq-1), first leakage at row m, collision order 2q-1,
# and divided-difference intersection multiplicity 2q-2.
for m, q in [(1, 3), (3, 3), (1, 5), (3, 5), (5, 3)]:
    P = W**2 + t**m
    Qbar = sp.integrate((p - xi**2)**(q - 1), (xi, 0, W)) / sp.Integer(m)
    Q = sp.expand(Qbar.subs(p, P))

    J = sp.expand(sp.diff(P, t) * sp.diff(Q, W) - sp.diff(P, W) * sp.diff(Q, t))
    checks.append((f"sharp J m={m},q={q}", sp.expand(J - t**(m*q - 1)) == 0))

    A = W**2
    B = sp.expand(Q.subs(t, 0))
    g = sp.gcd(sp.Poly(sp.diff(A, W), W), sp.Poly(sp.diff(B, W), W)).as_expr()
    A_m = sp.Poly(P, t).coeff_monomial(t**m)
    B_m = sp.Poly(Q, t).coeff_monomial(t**m)
    a = sp.cancel(sp.diff(A, W) / g)
    b = sp.cancel(sp.diff(B, W) / g)
    h = sp.cancel(A_m / a)
    checks.append((
        f"first leakage relation m={m},q={q}",
        sp.simplify(B_m - b*h) == 0 and sp.simplify(h.subs(W, 0)) != 0,
    ))

    collision = sp.expand(B - B.subs(W, -W))
    checks.append((
        f"collision order m={m},q={q}",
        order_at_zero(collision, W) == 2*q - 1,
    ))

    B_X = B.subs(W, X)
    B_Y = B.subs(W, Y)
    S_B = sp.cancel((B_X - B_Y) / (X - Y))
    restricted = sp.factor(S_B.subs(Y, -X))
    checks.append((
        f"Bezout-local order m={m},q={q}",
        order_at_zero(restricted, X) == 2*q - 2,
    ))

# The literal packet-04 leading normalization is exactly the extremal q=3
# collision: A=W^2, B=W^5+W^4.  Along the conjugate branch Y=-X,
# S_B=X^4, saturating (r-1)(s-1)=4.
A_X = X**2
A_Y = Y**2
B_X = X**5 + X**4
B_Y = Y**5 + Y**4
S_A = sp.cancel((A_X - A_Y) / (X - Y))
S_B = sp.cancel((B_X - B_Y) / (X - Y))
checks.append(("packet04 S_A", sp.expand(S_A - (X + Y)) == 0))
checks.append(("packet04 q=3 intersection", sp.expand(S_B.subs(Y, -X) - X**4) == 0))

# Small-ratio quotient filters in the strongest even-Delta sector.
def allowed_q(r, s, Delta):
    M = (r - 1) * (s - 1)
    return [
        q for q in range(3, Delta)
        if q % 2 == 1 and (Delta - 1) % q == 0 and 2*(q - 1) <= M
    ]

expected = {
    (2, 3): set(),
    (2, 5): {3},
    (2, 7): {3},
    (3, 4): {3},
    (2, 9): {3, 5},
    (3, 5): {3, 5},
}
for pair, target in expected.items():
    seen = set()
    for Delta in range(4, 200, 2):
        seen.update(allowed_q(*pair, Delta))
    checks.append((f"even-Delta quotient filter {pair}", seen == target))

failed = [name for name, ok in checks if not bool(ok)]
print(f"{len(checks)-len(failed)}/{len(checks)} exact checks PASS")
if failed:
    print("FAILED:", failed)
    raise SystemExit(1)
print("scoped verdict: sharp terminal controls saturate the collision/Bézout budget; small-ratio filters agree")
