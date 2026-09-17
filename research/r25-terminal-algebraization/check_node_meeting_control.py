#!/usr/bin/env python3
"""Exact symbolic regression for R25 target-side node-meeting control.

This checks only the explicit pair of target cubics in note 12. It is not a
Keller-pair checker and proves no unrestricted statement.
"""

import sympy as sp

X, Y, Z, W, S, T, c = sp.symbols("X Y Z W S T c")

d0 = Y**2 - X * (X - 1) ** 2
dc = (Y + c * (X - 1)) ** 2 - X * (X - 1) ** 2

phi0 = {X: W**2, Y: W * (W**2 - 1)}
phic = {X: S**2, Y: (S**2 - 1) * (S - c)}

checks = []


def check(name, condition):
    condition = bool(condition)
    checks.append((name, condition))
    print(f"{'PASS' if condition else 'FAIL'}: {name}")


check("d0(phi0)=0", sp.expand(d0.subs(phi0)) == 0)
check("dc(phic)=0", sp.expand(dc.subs(phic)) == 0)
check(
    "difference factorization",
    sp.expand(dc - d0 - c * (X - 1) * (c * X + 2 * Y - c)) == 0,
)
check(
    "dc restricted to D0 normalization",
    sp.expand(dc.subs(phi0) - c * (W**2 - 1) ** 2 * (2 * W + c)) == 0,
)
check(
    "d0 restricted to Dc normalization",
    sp.expand(d0.subs(phic) - c * (S**2 - 1) ** 2 * (c - 2 * S)) == 0,
)

# Homogeneous cubic and projective normalization of D0.
dc_h = Z * (Y + c * (X - Z)) ** 2 - X * (X - Z) ** 2
phi0_h = {X: S**2 * T, Y: S * (S**2 - T**2), Z: T**3}
projective_pullback = sp.expand(dc_h.subs(phi0_h))
expected_projective = c * T**4 * (S - T) ** 2 * (S + T) ** 2 * (2 * S + c * T)
check(
    "projective pullback factorization",
    sp.expand(projective_pullback - expected_projective) == 0,
)

restricted = sp.Poly(sp.expand(dc.subs(phi0)), W)
check("affine intersection degree is 5", restricted.degree() == 5)
check(
    "node contributes two on each normalization branch",
    sp.rem(restricted.as_expr(), (W - 1) ** 2 * (W + 1) ** 2, W) == 0,
)
projective_poly_T = sp.Poly(sp.expand(expected_projective), T)
t_order = min(monomial[0] for monomial, coeff in projective_poly_T.terms() if coeff != 0)
check("infinity intersection order is 4", t_order == 4)

# Intrinsic conductor g has degree 2. Multiplying by the other-component
# restriction gives the full conductor degree 2+5=7, matching C11.
g = W**2 - 1
H0 = sp.expand(g * dc.subs(phi0))
check("full conductor degree is 7", sp.Poly(H0, W).degree() == 7)
check("C11 degree identity 7=2*1+5", 7 == 2 * 1 + 5)

passed = sum(ok for _, ok in checks)
print(f"{passed}/{len(checks)} PASS")
if passed != len(checks):
    raise SystemExit(1)
