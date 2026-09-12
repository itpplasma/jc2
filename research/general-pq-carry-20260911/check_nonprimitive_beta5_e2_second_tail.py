#!/usr/bin/env python3
"""Exact second/third local-jet replay for the beta5 e=2 endpoint."""

import sympy as sp


J, C1, C2, C3, L = sp.symbols("J C1 C2 C3 L")
a10, a6, a2 = sp.symbols("a10 a6 a2")


def jet_terms(ell: int, coefficient: sp.Expr) -> tuple[sp.Expr, sp.Expr, sp.Expr]:
    """Return the epsilon^0, epsilon^1, epsilon^2, epsilon^3 terms."""
    alpha = sp.Rational(ell, 4)
    base = J**ell
    first = alpha * J ** (ell - 4) * C1
    second = (alpha * J ** (ell - 4) * C2
              + sp.binomial(alpha, 2) * J ** (ell - 8) * C1**2)
    third = (alpha * J ** (ell - 4) * C3
             + 2 * sp.binomial(alpha, 2) * J ** (ell - 8) * C1 * C2
             + sp.binomial(alpha, 3) * J ** (ell - 12) * C1**3)
    return tuple(sp.expand(coefficient * value) for value in (base, first, second, third))


def main() -> None:
    modes = ((6, sp.Integer(1)), (5, a10), (3, a6), (1, a2))
    jets = [sum(jet_terms(ell, coefficient)[order]
                for ell, coefficient in modes)
            for order in range(4)]
    c1, c2, c3 = jets[1:]

    expected_c1 = C1 * (6 * J**5 + 5 * a10 * J**4 + 3 * a6 * J**2 + a2) / (4 * J**3)
    expected_c2 = (C2 * (6 * J**5 + 5 * a10 * J**4 + 3 * a6 * J**2 + a2) / (4 * J**3)
                   + C1**2 * (12 * J + 5 * a10 - 3 * a6 / J**2 - 3 * a2 / J**4) / (32 * J**3))
    assert sp.factor(c1 - expected_c1) == 0
    assert sp.factor(c2 - expected_c2) == 0

    # In the a6-first stratum, the first-row condition gives C1=J*L.
    # The displayed limit is the unique most singular second-jet term.
    c2_a6 = c2.subs({a2: 0, C1: J * L})
    assert sp.limit(J**3 * c2_a6, J, 0) == -sp.Rational(3, 32) * a6 * L**2

    # In the a10-only stratum there is no first-jet divisibility, but the
    # second jet has a unit J^-3 coefficient when a10 is nonzero.
    c2_a10 = c2.subs({a2: 0, a6: 0})
    assert sp.limit(J**3 * c2_a10, J, 0) == sp.Rational(5, 32) * a10 * C1**2

    # If every fractional lower column is zero, the square-core top mode has
    # the expected weaker J^-2 second-jet detector.
    c2_top = c2.subs({a2: 0, a6: 0, a10: 0})
    assert sp.limit(J**2 * c2_top, J, 0) == sp.Rational(3, 8) * C1**2

    # The next a10-only jet, after C1=J^2 L, has the exact residual pole shown
    # in the note; C3 contributes only regular terms at this order.
    c3_a10 = c3.subs({a2: 0, a6: 0, C1: J**2 * L})
    assert sp.simplify(
        sp.limit(J * c3_a10, J, 0)
        - sp.Rational(5, 128) * a10 * L * (8 * C2 - L**2)
    ) == 0

    print("nonprimitive beta5 e=2 second-tail detector: exact replay passed")
    print("a6-first second condition: J^3 divides (C1/J)^2")
    print("a10-only second condition: J^3 divides C1^2")
    print("a10-only third condition after C1=J^2 L: J divides L*(8*C2-L^2)")


if __name__ == "__main__":
    main()
