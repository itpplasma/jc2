#!/usr/bin/env python3
"""Exact controls for the B0 negative-face rational-time packets.

The controls independently differentiate the character decoder, replay the
resonant and nonresonant face strata, and check the lowest-angular escape
formula.  They do not certify the source-to-face adapter or B0 closure.
"""

from __future__ import annotations

import sympy as sp


x, y, T = sp.symbols("x y T")


def jacobian(f: sp.Expr, g: sp.Expr) -> sp.Expr:
    return sp.diff(f, x) * sp.diff(g, y) - sp.diff(f, y) * sp.diff(g, x)


def check_decoder() -> None:
    # One-root nonresonant control: p=1,q=2,a=0,b=2,D=2.
    T1 = x * y**2
    h1 = y**2 * (T1 - 3)
    B1 = (T1 - 3) / (sp.Rational(3, 2) * T1)
    R1 = -x * y * B1 / (2 * h1)
    assert sp.factor(jacobian(h1, R1)) == 1

    # Two simple resonant roots: p=1,q=3,a=0,b=2,D=2,
    # rho=1 and lambda=1, so both beta values are integral.
    T2 = x * y**3
    h2 = y**2 * (T2**2 - 1)
    B2 = (T2**2 - 3) / (3 * (T2**2 - 1))
    R2 = -x * y * B2 / (2 * h2)
    assert sp.factor(jacobian(h2, R2)) == 1


def check_finite_polynomial_test() -> None:
    # A nonresonant two-root face has rho=1, lambda=1/2, e0=1 and
    # beta=1/2 at both roots.  The degree budget says L=1 but two required
    # simple numerator zeros make the finite system inconsistent.
    t = sp.symbols("t")
    f = T**2 - 1
    V = T
    a0, a1 = sp.symbols("a0 a1")
    A = a0 + a1 * T
    identity = sp.expand(
        T * f * (V * sp.diff(A, T) - sp.diff(V, T) * A)
        + (f + sp.Rational(1, 2) * T * sp.diff(f, T)) * V * A
        - f * V**2
    )
    equations = sp.Poly(identity, T).all_coeffs()
    assert sp.linsolve(equations, (a0, a1)) == sp.EmptySet

    # The resonant example has V=(T^2-1), L=2 and the displayed B2 is
    # represented by A=(T^2-3)/3; verify the literal identity directly.
    A2 = (T**2 - 3) / 3
    f2 = T**2 - 1
    V2 = T**2 - 1
    identity2 = sp.factor(
        T * f2 * (V2 * sp.diff(A2, T) - sp.diff(V2, T) * A2)
        + (f2 + T * sp.diff(f2, T)) * V2 * A2
        - f2 * V2**2
    )
    assert identity2 == 0


def check_lowest_angular_escape() -> None:
    # p=1,q=2, M=xy^2, Phi=M^2, delta=-J(Phi,-), f=y has angular
    # degree nu=-1.  The first two iterates match the closed formula.
    M = x * y**2
    Phi = M**2

    def delta(f: sp.Expr) -> sp.Expr:
        return sp.expand(-jacobian(Phi, f))

    f0 = y
    f1 = delta(f0)
    f2 = delta(f1)
    factor = M * (2 * M) / (x * y)
    assert sp.expand(f1 - (-1) * factor * f0) == 0
    assert sp.expand(f2 - ((-1) * (-2)) * factor**2 * f0) == 0


def main() -> None:
    check_decoder()
    check_finite_polynomial_test()
    check_lowest_angular_escape()
    print("PASS: independent B0 negative-face rational-time controls")


if __name__ == "__main__":
    main()
