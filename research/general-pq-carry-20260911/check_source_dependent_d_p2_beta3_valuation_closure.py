"""Exact replay for the p=2, beta=3 moving-D valuation-cone closure."""

from __future__ import annotations

from fractions import Fraction

import sympy as sp


c, d = sp.symbols("c d")


def block(r: int, k: int, residue: int) -> sp.Expr:
    """Return the exact raw D^(-k) coefficient at one t residue."""
    out = 0
    # The inequality h <= floor(2m/3) bounds m for each fixed r,k.
    for m in range(100):
        n, e = divmod(2 * m, 3)
        if e != residue:
            continue
        h = 2 * m - r - k
        if 0 <= h <= n:
            out += (
                sp.binomial(sp.Rational(r, 2), m)
                * c**m
                * sp.binomial(n, h)
                * (-d) ** (n - h)
            )
    return sp.factor(out)


def assert_principal_term(r: int) -> None:
    assert r > 0 and r % 2 == 1
    K = (r + 1) // 2
    n, residue = divmod(2 * K, 3)
    terms = []
    for m in range(100):
        nn, ee = divmod(2 * m, 3)
        h = 2 * m - r - 1
        if ee == residue and 0 <= h <= nn:
            term = sp.factor(
                sp.binomial(sp.Rational(r, 2), m)
                * c**m
                * sp.binomial(nn, h)
                * (-d) ** (nn - h)
            )
            if term != 0:
                terms.append((m, h, term))
    assert terms and terms[0][0:2] == (K, 0)
    expected = sp.factor(
        (-1) ** n * sp.binomial(sp.Rational(r, 2), K) * c**K * d**n
    )
    assert terms[0][2] == expected
    # For the R1 carry, h=2(m-K), so the same-residue terms are
    # m=K+3s and h=6s.
    assert all(m == K + h // 2 for m, h, _ in terms if h % 2 == 0)


def assert_no_even_or_negative_t_terms() -> None:
    for r in range(-40, 42):
        if r % 2 == 0 or r < 0:
            assert block(r, 1, 1) == 0
            assert block(r, 2, 1) == 0
    # Positive odd columns are exactly the possible t terms at these rows.
    assert any(block(r, 1, 1) != 0 for r in range(1, 40, 2))
    assert any(block(r, 2, 1) != 0 for r in range(1, 40, 2))


def assert_cone_separates() -> None:
    # The source-attached discriminator and two generic strict-cone points.
    for u, v in ((Fraction(1), Fraction(-2)), (Fraction(2), Fraction(-4)), (Fraction(3), Fraction(-5))):
        assert 3 * u + 2 * v < 0
        assert 3 * u - 4 * v > 0
    # The two valuation gaps used in the triangular argument are positive.
    u, v = Fraction(1), Fraction(-2)
    assert -3 * u - 2 * v > 0
    assert 3 * u - 4 * v > 0


def main() -> None:
    for r in range(1, 80, 2):
        assert_principal_term(r)
    assert_no_even_or_negative_t_terms()
    assert_cone_separates()
    print("p=2,beta=3 moving-D valuation cone: exact term replay passed")
    print("R1 triangularly sees every positive odd column; [t]R2 has no residual source carrier")
    print("scope: strict valuation cone, one active digit; endpoints and plane descent remain open")


if __name__ == "__main__":
    main()
