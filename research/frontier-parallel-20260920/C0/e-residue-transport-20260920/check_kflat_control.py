#!/usr/bin/env python3
"""Independent exact control for the E-lane K_flat value-algebra example.

The trace is reconstructed from Newton power sums, rather than from the
author's multiplication-matrix routine.  This is a diagnostic control only:
it is not a polynomial Keller source and does not close the E route.
"""

from __future__ import annotations

import sympy as sp


T, t, w = sp.symbols("T t w")
K = sp.QQ.frac_field(t)
D_expr = T**4 + t * T**2 - t**3
D = sp.Poly(D_expr, T, domain=K)


def reduce_mod(f: sp.Expr) -> sp.Expr:
    num, den = sp.fraction(sp.cancel(f))
    num_poly = sp.Poly(num, T, domain=K)
    den_poly = sp.Poly(den, T, domain=K)
    return (num_poly * sp.invert(den_poly, D)).rem(D).as_expr()


def nabla(f: sp.Expr) -> sp.Expr:
    c = reduce_mod(-sp.diff(D_expr, t) / sp.diff(D_expr, T))
    return reduce_mod(sp.diff(f, t) + c * sp.diff(f, T))


# Newton sums for T^4 + t T^2 - t^3.  This avoids a multiplication trace.
POWER_SUMS = (sp.Integer(4), sp.Integer(0), -2 * t, sp.Integer(0))


def trace(f: sp.Expr) -> sp.Expr:
    p = sp.Poly(reduce_mod(f), T, domain=K)
    return sp.factor(sum(p.nth(i) * POWER_SUMS[i] for i in range(4)))


def coefficient_vector(f: sp.Expr) -> sp.Matrix:
    p = sp.Poly(reduce_mod(f), T, domain=K)
    return sp.Matrix([p.nth(i) for i in range(4)])


def main() -> None:
    c = reduce_mod(-sp.diff(D_expr, t) / sp.diff(D_expr, T))
    r = T**2 + t / 2
    assert sp.factor(c - T * (T**2 + 6 * t**2 + 2 * t) / (2 * t**2 * (1 + 4 * t))) == 0
    assert coefficient_vector(1).dot(coefficient_vector(T)) == 0  # sanity: vectors are distinct

    H_rows = [1, T, c, nabla(c)]
    assert sp.Matrix.hstack(*(coefficient_vector(h) for h in H_rows)).rank() == 3
    assert [trace(h * r) for h in H_rows] == [0, 0, 0, 0]
    assert sp.factor(nabla(r) - (1 + 6 * t) / (t * (1 + 4 * t)) * r) == 0
    assert sp.factor(trace(r**2) - t**2 * (1 + 4 * t)) == 0

    # The parametrization is birational on the dense open T != 0 and has no
    # common differential zero, so it supplies the stated A^1 normalization.
    p = w**4 - w**2
    q = w**3 - w
    assert sp.expand(D_expr.subs({t: p, T: q}, simultaneous=True)) == 0
    assert sp.cancel(p / q - w) == 0
    assert sp.gcd(sp.diff(p, w), sp.diff(q, w)) == 1
    assert sp.factor(sp.discriminant(D_expr, T)) == -16 * t**7 * (4 * t + 1) ** 2

    # For roots alpha,-alpha,beta,-beta with alpha*beta squared = -t^3,
    # the squared cross-ratio is (t+2s)/(t-2s), whose symmetric invariant is
    # 4/(1+4t); its derivative is nonzero in C(t).
    s = sp.symbols("s")
    R = (t + 2 * s) / (t - 2 * s)
    cross_num, _ = sp.fraction(sp.together(R + 1 / R + 2 - 4 / (1 + 4 * t)))
    assert sp.rem(sp.Poly(cross_num, s), sp.Poly(s**2 + t**3, s)).is_zero
    assert sp.diff(4 / (1 + 4 * t), t) != 0

    print("PASS: independent K_flat value-algebra control")


if __name__ == "__main__":
    main()
