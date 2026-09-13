#!/usr/bin/env python3
"""Hostile controls for actual finite contact and source-root descent.

Predictions fixed before execution:
* Constant prefixes split without x inversion, including their merging
  zero stratum; nonconstant prefixes can introduce genuine x poles.
* The complete four-phase tail has one deficient constant coefficient,
  -A**4*x**2*u**38, and no u**39 term. Lower elementary coefficients
  obey the stronger orbit bound, not naive integer rounding.
* The full jet can have denominator four when the leading ratio has
  denominator two. Negative active indices can also supply the last drop.
* Exact finite contact and an exact differential do not force packet
  equality. A polynomial primitive root can still have a boundary pole,
  whereas its effective root is regular and retains a nonzero carry.

These are symbolic structural controls, NOT polynomial Keller examples
or universal proofs. Their oracles are explicit products, substitutions,
Jacobian calculations and distinct exact coefficients.
"""
from __future__ import annotations

from math import gcd, lcm

import sympy as sp


def zero(expr: sp.Expr) -> None:
    assert sp.cancel(expr) == 0, expr


def order(expr: sp.Expr, variable: sp.Symbol) -> int | float:
    if sp.expand(expr) == 0:
        return float("inf")
    return min(monomial[0] for monomial, _ in sp.Poly(expr, variable).terms())


def constant_prefixes() -> None:
    x, u, V, W, a = sp.symbols("x u V W a")
    left = (V-1-a*u**3)**2-x*u**7
    right = (V-1+a*u**3)**2-x*u**7
    normalized = sp.cancel((left*right).subs(V, 1+u**3*W)/u**12)
    zero(normalized-((W-a)**2-x*u)*((W+a)**2-x*u))
    sp.Poly(normalized, x, u, W, a)
    zero((left*right).subs(a, 0)-((V-1)**2-x*u**7)**2)

    # The x-dependent separation is not a permitted constant-prefix unit.
    polar_root = x+u/(2*x)-u**2/(8*x**3)
    assert sp.expand(polar_root).coeff(u, 1) == 1/(2*x)
    zero(sp.series(polar_root**2-x**2-u, u, 0, 3).removeO())


def full_scalar_orbit() -> None:
    z, tau, W = sp.symbols("z tau W")
    A, B, C, D, E = sp.symbols("A B C D E")
    phases = (sp.Integer(1), sp.I, sp.Integer(-1), -sp.I)
    roots = [A*z*xi**(-7)*tau**19+B*xi**(-8)*tau**20
             +C*z*xi**(-9)*tau**21+D*xi**(-10)*tau**22
             +E*z*xi**(-11)*tau**23 for xi in phases]
    norm = sp.Poly(sp.expand(sp.prod(W-root for root in roots)), W)
    for ell in range(1, 4):
        assert order(norm.nth(4-ell), tau) >= 20*ell
    constant = norm.nth(0)
    zero(sp.expand(constant).coeff(tau, 76)+A**4*z**4)
    assert order(constant+A**4*z**4*tau**76, tau) >= 80
    for coefficient in norm.all_coeffs():
        assert all(power[0] % 2 == 0
                   for power, _ in sp.Poly(coefficient, z).terms())
        assert all(power[0] % 2 == 0
                   for power, _ in sp.Poly(coefficient, tau).terms())

    # An integral block can have roots whose later coefficients have poles.
    v = sp.symbols("v")
    root = z+v**2/(4*z**3)
    zero(sp.series(root**4-z**4-v**2, v, 0, 4).removeO())
    assert sp.expand(root).coeff(v, 2) == 1/(4*z**3)


def active_denominators_and_key() -> None:
    v, T = sp.symbols("v T")
    phases = (sp.Integer(1), sp.I, sp.Integer(-1), -sp.I)
    q = v**6+v**5
    assert [eta for eta in phases if sp.expand(q.subs(v, eta*v)-q) == 0] == [1]
    norm = sp.expand(sp.prod(T-q.subs(v, eta*v) for eta in phases))
    zero(norm-(T**4-2*T**2*v**12-4*T*v**16-v**20+v**24))
    # Reducing actual powers 4:6 to 2:3 would miss this earlier key.
    first_key = sp.expand(q**2-v**12)
    assert sp.degree(first_key, v) == 11
    assert first_key.coeff(v, 11) == 2

    for p, indices, expected in ((12, (18, -5), 12), (12, (18, -4), 6),
                                 (12, (18, 0), 2), (4, (6, 5), 4),
                                 (4, (6,), 2)):
        denominator = lcm(*(p//gcd(p, r) for r in indices))
        assert denominator == expected == p//gcd(p, *indices)


def contact_is_not_equality() -> None:
    v, u = sp.symbols("v u")
    s, q = v**2-1, v**3-sp.Rational(3, 2)*v
    primitive = sp.Rational(2, 5)*v**5-v**3
    zero(q*sp.diff(s, v)-sp.diff(primitive, v))
    expansion = sp.series((1+u**2)**sp.Rational(3, 2)/u**3
                          -sp.Rational(3, 2)*(1+u**2)**sp.Rational(1, 2)/u,
                          u, 0, 5).removeO().expand()
    zero(expansion-(u**(-3)-sp.Rational(3, 8)*u+sp.Rational(1, 8)*u**3))
    assert expansion.coeff(u, 2) == 0  # No s**(-1) term.
    assert expansion.coeff(u, 3) != 0  # Yet a genuine later remainder.


def source_roots_are_distinct_objects() -> None:
    x, y, t, Y, c, v = sp.symbols("x y t Y c v")
    R = x**2*y**4-y
    P, Q = R**2, R**3
    D = x*y**2
    zero(sp.diff(P, x)*sp.diff(Q, y)-sp.diff(P, y)*sp.diff(Q, x))
    Rj = sp.expand(R.subs({x: t**3, y: t**(-2)+Y}, simultaneous=True))
    sp.Poly(Rj, t, Y)
    zero(Rj.subs(t, 0)-3*Y)
    Dj = sp.expand(D.subs({x: t**3, y: t**(-2)+Y}, simultaneous=True))
    zero(Dj-(1/t+2*t*Y+t**3*Y**2))
    zero(R-D**2+y)

    # At the strict slope threshold the approximate root really has a pole.
    bad_P = x**2*y**6+2*c*y**3
    bad_root = x*y**3+c/x
    zero(bad_root**2-bad_P-c**2/x**2)
    zero((t**6*(bad_P.subs({x: t**3, y: t**(-2)*Y},
                           simultaneous=True)-v)).expand()
         -(Y**6+2*c*Y**3-v*t**6))


def main() -> None:
    for check in (constant_prefixes, full_scalar_orbit,
                  active_denominators_and_key, contact_is_not_equality,
                  source_roots_are_distinct_objects):
        check()
        print("PASS:", check.__name__)
    print("Five hostile-control groups; symbolic evidence only, not a JC2 proof.")


if __name__ == "__main__":
    main()
