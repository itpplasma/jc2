#!/usr/bin/env python3
"""Exact checks for one quartic-profile R2/J2/membership prefix."""
import sympy as sp

s, u = sp.symbols("s u")
d, h, k = 4, 2, 5
p, q, w, D = 8, 20, 14, 26
kappa = sp.Integer(-2)

for a in (0, 2):
    x = s - a
    A0 = sp.expand(x**16 * (x**2 - 1) ** 4)
    B0 = sp.expand(x**40 * (x**2 - 1) ** 10)
    G0 = sp.expand(x**28 * (x**2 - 1) ** 7)
    A1 = sp.expand(sp.cancel(p * A0 / x**2))
    B1 = sp.expand(sp.cancel(q * B0 / x**2))
    G1 = sp.expand(sp.cancel(G0 * (sp.Rational(1, 2) / x**3 + w / x**2)))
    A2 = sp.expand(sp.cancel(sp.binomial(p, 2) * A0 / x**4))
    B2 = sp.expand(sp.cancel(sp.binomial(q, 2) * B0 / x**4))
    G2 = sp.expand(
        sp.Rational(13, 2)
        * x**23
        * (x**2 - 1) ** 6
        * (14 * x**3 + x**2 + 84 * x - 1)
    )

    # Leading power and the exact z^2 common-power row.
    assert sp.expand(B0**h - A0**k) == 0
    R1 = h * B0 ** (h - 1) * B1 - k * A0 ** (k - 1) * A1
    assert sp.cancel(R1) == 0
    R2 = (
        h * B0 ** (h - 1) * B2
        + sp.binomial(h, 2) * B0 ** (h - 2) * B1**2
        - k * A0 ** (k - 1) * A2
        - sp.binomial(k, 2) * A0 ** (k - 2) * A1**2
    )
    assert sp.cancel(R2) == 0

    # J1 fixes the nonzero Jacobian and J2 uses the correctly indexed weights.
    J0 = w * sp.diff(A0, s) * G0 - p * A0 * sp.diff(G0, s)
    assert sp.cancel(J0) == 0
    E1 = (
        (w - 1) * sp.diff(A0, s) * G1
        - p * A0 * sp.diff(G1, s)
        + w * sp.diff(A1, s) * G0
        - (p - 1) * A1 * sp.diff(G0, s)
    )
    assert sp.cancel(E1 - h * kappa * B0) == 0
    J2 = (
        (w - 2) * sp.diff(A0, s) * G2
        - p * A0 * sp.diff(G2, s)
        + (w - 1) * sp.diff(A1, s) * G1
        - (p - 1) * A1 * sp.diff(G1, s)
        + w * sp.diff(A2, s) * G0
        - (p - 2) * A2 * sp.diff(G0, s)
    )
    assert sp.cancel(J2 - h * kappa * B1) == 0

    # Marked-coordinate membership rows; do not translate s in u=1/s.
    HP = sp.expand(
        u**18 * A2.subs(s, 1 / u)
        - 7 * u**20 * A1.subs(s, 1 / u)
        + 28 * u**22 * A0.subs(s, 1 / u)
    )
    HQ = sp.expand(
        u**54 * B2.subs(s, 1 / u)
        - 19 * u**56 * B1.subs(s, 1 / u)
        + 190 * u**58 * B0.subs(s, 1 / u)
    )
    HP_poly, HQ_poly = sp.Poly(HP, u), sp.Poly(HQ, u)
    assert all(m[0] >= 0 for m in HP_poly.monoms())
    assert all(m[0] >= 0 for m in HQ_poly.monoms())
    if a == 0:
        assert HP_poly.is_zero and HQ_poly.is_zero
    else:
        assert HP_poly.degree() == 22 and HQ_poly.degree() == 58

print("PASS: R2, J1/J2, and marked H_(p-2), H_(q-2) for a=0 and a=2.")
print("LIMIT: finite prefix only; R28 and coefficient endpoints remain open.")
