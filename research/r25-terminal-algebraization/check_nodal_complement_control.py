#!/usr/bin/env python3
"""Exact algebraic regression for R25 note 14.

This checks the nodal cubic normalizations and the affine-disjoint level-cubic
projective intersection. It does not check the topological Zariski--van Kampen
argument and is not a Keller-pair checker.
"""

import sympy as sp

x, y, X, Y, Z, W, S, T = sp.symbols("x y X Y Z W S T")

d0 = y**2 - x * (x - 1) ** 2
dstar = d0 + sp.Rational(4, 27)

phi0 = {x: W**2, y: W * (W**2 - 1)}
phistar = {x: W**2 + sp.Rational(4, 3), y: W * (W**2 + 1)}

checks = []


def check(name, condition):
    ok = bool(condition)
    checks.append((name, ok))
    print(f"{'PASS' if ok else 'FAIL'}: {name}")


check("d0(phi0)=0", sp.expand(d0.subs(phi0)) == 0)
check("d0(phistar)=-4/27", sp.expand(d0.subs(phistar) + sp.Rational(4, 27)) == 0)
check("dstar(phistar)=0", sp.expand(dstar.subs(phistar)) == 0)
check("level curves are affine-disjoint", sp.expand(dstar - d0) == sp.Rational(4, 27))

# Discriminant in y for the selected cubic.
disc = sp.factor(sp.discriminant(sp.Poly(d0, y), y))
check("vertical discriminant is 4*x*(x-1)^2", sp.expand(disc - 4 * x * (x - 1) ** 2) == 0)

# Singular point of Dstar is (1/3,0).
fx = sp.diff(dstar, x)
fy = sp.diff(dstar, y)
check("Dstar node lies at (1/3,0)", dstar.subs({x: sp.Rational(1, 3), y: 0}) == 0 and fx.subs({x: sp.Rational(1, 3), y: 0}) == 0 and fy.subs({x: sp.Rational(1, 3), y: 0}) == 0)

# Projective intersection: all nine units occur at T=0 on D0.
dstar_h = Z * Y**2 - X * (X - Z) ** 2 + sp.Rational(4, 27) * Z**3
phi0_h = {X: S**2 * T, Y: S * (S**2 - T**2), Z: T**3}
pullback = sp.expand(dstar_h.subs(phi0_h))
check("projective pullback is (4/27)T^9", sp.expand(pullback - sp.Rational(4, 27) * T**9) == 0)
check("projective intersection multiplicity at infinity is 9", sp.Poly(pullback, T).degree() == 9 and sp.Poly(pullback, T).terms() == [((9,), sp.Rational(4, 27))])

# The other-component factor is a unit on the selected normalization.
check("other component restricts to constant 4/27", sp.expand(dstar.subs(phi0) - sp.Rational(4, 27)) == 0)

passed = sum(ok for _, ok in checks)
print(f"{passed}/{len(checks)} PASS")
if passed != len(checks):
    raise SystemExit(1)
