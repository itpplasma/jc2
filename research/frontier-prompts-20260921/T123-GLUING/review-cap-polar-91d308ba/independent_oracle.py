#!/usr/bin/env python3
"""Independent small oracle for the CP algebraic core.

This is deliberately not a copy of the author checker: it computes local
gradient lengths by a direct resultant and reconstructs the weighted bound
from independently chosen invariant germs.  It does not test source/cap
applicability or the all-index polynomial construction.
"""
from __future__ import annotations

from math import gcd
import sympy as sp

s, t, x = sp.symbols("s t x")


def ord_at_zero(poly: sp.Expr, var: sp.Symbol) -> int:
    p = sp.Poly(sp.expand(poly), var)
    if p.is_zero:
        raise AssertionError("zero resultant")
    return min(mon[0] for mon, coeff in p.terms())


def milnor(h: sp.Expr) -> int:
    hs, ht = sp.diff(h, s), sp.diff(h, t)
    # The examples have ht monic in t, so the resultant order is the local
    # colength of the gradient ideal, not a global critical-point count.
    return ord_at_zero(sp.resultant(hs, ht, t), s)


def main() -> None:
    rows = 0
    for H in range(2, 15):
        for A in range(1, H):
            if gcd(A, H) != 1:
                continue
            # The mixed term is chosen only when it has the same (A,1)-weight
            # as the two pure terms; every displayed monomial is H-invariant.
            terms = [s**H + t**H]
            for i in range(1, H // A + 1):
                j = H - A * i
                if j > 0:
                    terms.append(s**H + s**i * t**j + t**H)
            for h in terms:
                assert all((A * i + j) % H == 0
                           for (i, j), coeff in sp.Poly(h, s, t).terms())
                nu = milnor(h)
                assert (nu - 1) % H == 0
                kappa = (nu + H - 1) // H
                assert A * nu >= (H - A) * (H - 1)
                assert H <= A * kappa + 1
                # Pull back the two *partials*, not the derivative of h(x^A,t).
                pulled = sp.resultant(sp.diff(h, s).subs(s, x**A),
                                      sp.diff(h, t).subs(s, x**A), t)
                assert ord_at_zero(pulled, x) == A * nu
                rows += 1

    # A direct finite-map seed, independent of the author's number-field seed:
    # p^3-q^2 has degree 2 and constant Wronskian.
    z = sp.symbols("z")
    p = z**2 - 1
    q = z**3 - sp.Rational(3, 2) * z
    delta = sp.expand(p**3 - q**2)
    W = sp.expand(2 * p * sp.diff(q, z) - 3 * sp.diff(p, z) * q)
    assert sp.degree(delta, z) == 2
    assert W == 3
    P = t**2 - s**2
    Q = t**3 - sp.Rational(3, 2) * s**2 * t
    J = sp.expand(sp.diff(P, s) * sp.diff(Q, t)
                  - sp.diff(P, t) * sp.diff(Q, s))
    assert J == 3 * s**3
    assert ord_at_zero(sp.resultant(P, Q, t), s) == 6

    # Independent scalar consequences used by the bounded-loss consumer.
    for H in range(2, 25):
        for A in range(1, H + 4):
            if (H * 5 - 1) % A:
                continue
            e = (H * 5 - 1) // A
            if e <= H:
                continue
            assert gcd(A, H) == 1
            kappa = (H - 1 + A - 1) // A
            assert e <= 5 * kappa + sp.Rational(4, A)

    print(f"PASS: {rows} independently reconstructed invariant-germ rows; "
          "finite-map seed and scalar consequences verified.")
    print("This oracle does not certify source/cap applicability or universal coverage.")


if __name__ == "__main__":
    main()
