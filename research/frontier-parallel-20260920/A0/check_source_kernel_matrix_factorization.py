#!/usr/bin/env python3
"""Independent exact controls for the A0-11 source-kernel packet.

This checker exercises only the displayed local and finite algebra controls;
it is not a verifier of the source-to-normalizer hypotheses or of the global
annihilation step.
"""

from __future__ import annotations

import sympy as sp


u, v, y = sp.symbols("u v y")


def u_order(expr: sp.Expr) -> int:
    """Order at u=0 of a nonzero rational function in u,v."""
    expr = sp.cancel(expr)
    if expr == 0:
        raise AssertionError("zero has no finite u-order")
    num, den = sp.fraction(expr)

    def order_poly(poly: sp.Expr) -> int:
        terms = sp.Poly(poly, u).as_dict()
        nonzero = [mon[0] for mon, coeff in terms.items() if coeff != 0]
        if not nonzero:
            raise AssertionError("zero polynomial")
        return min(nonzero)

    return order_poly(num) - order_poly(den)


def newton_sums(m: int, limit: int) -> list[sp.Expr]:
    """Power sums for y^m + u^(-1)y - v*u^(-1)."""
    coeff = [sp.Integer(0)] * (m + 1)
    coeff[m - 1] = 1 / u
    coeff[m] = -v / u
    power = [sp.Integer(m)]
    for k in range(1, limit + 1):
        if k <= m:
            total = sum(coeff[i] * power[k - i] for i in range(1, k))
            total += k * coeff[k]
        else:
            total = sum(coeff[i] * power[k - i] for i in range(1, m + 1))
        power.append(sp.factor(-total))
    return power


def check_tame_frames() -> None:
    for e in (1, 2, 3, 5):
        for n in range(-4, 7):
            dt_over_t = sp.Rational(1, e) * sum(r - n for r in range(e))
            expected = sp.Rational(e - 1, 2) - n
            assert sp.simplify(dt_over_t - expected) == 0
            dh_over_h = sp.simplify(dt_over_t / e)
            assert sp.simplify(dh_over_h - (sp.Rational(e - 1, 2) - n) / e) == 0
        assert sp.simplify((sp.Rational(e - 1, 2) - 1) / e) == (
            sp.Rational(e - 1, 2) - 1
        ) / e


def check_fm_controls() -> None:
    for m in range(2, 9):
        power = newton_sums(m, 2 * m + 8)
        assert sp.simplify(power[m - 1] + sp.Rational(m - 1, 1) / u) == 0
        for k in range(1, 4):
            j = k * (m - 1)
            assert sp.simplify((u**k * power[j]).subs(u, 0) - (-1) ** k * (m - 1)) == 0

        # F_d is spanned by 1,...,y^d below the conductor.  After the
        # conductor, F_d=y^d S and the basis 1,a,...,a^(m-1) of S gives
        # y^(d-m+1),...,y^d (not the forward powers).
        for d in range(0, m + 5):
            indices = range(d + 1) if d < m - 1 else range(d - m + 1, d + 1)
            nonzero = [power[j] for j in indices if power[j] != 0]
            assert min(u_order(term) for term in nonzero) == -(d // (m - 1))

        # At u=0 the a-chart relation is a^(m-1)(v*a-1), with one
        # missing factor of index m-1 and one retained simple factor.
        a = sp.symbols("a")
        relation = v * a**m - a ** (m - 1) - u
        assert sp.factor(relation.subs(u, 0)) == a ** (m - 1) * (v * a - 1)
        jacobian_at_a = m * v * a - (m - 1)
        assert sp.simplify(jacobian_at_a.subs(a, 0) + (m - 1)) == 0
        assert sp.simplify(jacobian_at_a.subs(a, 1 / v) - 1) == 0
        assert sp.Poly(1 + m * u * y ** (m - 1), u, y).total_degree() > 0


def check_m2_gram_and_factorization() -> None:
    M_y = sp.Matrix([[0, v / u], [1, -1 / u]])
    identity = sp.eye(2)
    assert M_y**2 + (1 / u) * M_y - (v / u) * identity == sp.zeros(2)

    power = newton_sums(2, 18)
    for d in range(1, 7):
        gram = sp.Matrix(
            [
                [power[2 * d - 2], power[2 * d - 1]],
                [power[2 * d - 1], power[2 * d]],
            ]
        )
        expected = v ** (2 * d - 2) * (1 + 4 * u * v) / u ** (2 * d)
        assert sp.factor(gram.det() - expected) == 0

    # The displayed F_2 source-kernel presentation for a=u.
    M = sp.diag(u, 1)
    N = sp.diag(1, u)
    assert M * N == u * sp.eye(2)
    assert N * M == u * sp.eye(2)
    assert sp.factor(M.det()) == u
    assert sp.factor(N.det()) == u


def main() -> None:
    check_tame_frames()
    check_fm_controls()
    check_m2_gram_and_factorization()
    print("PASS: A0-11 tame, F_m, Gram, and matrix-factorization controls")


if __name__ == "__main__":
    main()
