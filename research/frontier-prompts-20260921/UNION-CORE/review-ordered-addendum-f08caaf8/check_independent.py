#!/usr/bin/env python3
"""Small independent oracle for the two load-bearing algebraic repairs.

This is deliberately not a copy of either packet checker.  It certifies only
the cubic simultaneous-event datum and the numerical implication used by the
source-capacity certificate; it does not certify the topology or source
applicability.
"""
from __future__ import annotations

from fractions import Fraction
import sympy as sp


def main() -> None:
    u = sp.symbols("u")

    # Exact simultaneous node/collapse witness from review-addendum.md.
    f_left = (u - 1) ** 2 * (u + sp.Rational(2, 3)) ** 3
    f_right = (u - 3) ** 2 * (u + 2) ** 3
    cubic = 90 * u**3 + 65 * u**2 - 400 * u - 484
    assert sp.expand(f_left - f_right) == sp.Rational(4, 27) * cubic
    assert sp.gcd(cubic, sp.diff(cubic, u)) == 1
    assert sp.Poly(cubic, u).count_roots(1, 3) == 1
    # At the unique root theta in (1,3), the three outer roots are nonzero.
    # The cubic shares no root with either outer factor; on (1,3), each
    # displayed outer factor is then strictly positive.
    assert sp.gcd(cubic, sp.Poly(f_left, u).as_expr()) == 1
    assert sp.gcd(cubic, sp.Poly(f_right, u).as_expr()) == 1

    # Independent arithmetic replay of the certificate direction.  For a
    # branch of multiplicity m and assigned orbit data (a,j,t), the tree
    # inequality gives r <= m*j-a+1; summing and using t <= e-j gives
    # sum(r) <= (m-1)j.
    for m in range(1, 8):
        for e in range(1, 10):
            for j in range(e):
                for t in range(1, e - j + 1):
                    # Worst case for the summed retained contribution.
                    bound = m * j - e + t
                    assert bound <= (m - 1) * j

    # Check the final sign implication on a grid of valid integer data.  We
    # use a diagonal incidence matrix, so the certificate hypotheses are
    # transparent and no packet checker code is reused.
    for h in range(2, 8):
        for k in range(2, 7):
            for r in range(k + 1, 15):
                if h * k > r:
                    continue
                weights = [Fraction(k, r)] * h
                assert sum(weights) <= 1
                I = h * (k - 1)
                assert I >= 2
                # The certificate's RHS is 1-I <= -1 while 1-L >= 0.
                assert 1 - sum(weights) >= 0
                assert 1 - I < 0

    # Endpoint k=1: (r-h)E <= 1 contradicts E>=2 when r>=h+1.
    for h in range(2, 8):
        for r in range(h + 1, 15):
            assert (r - h) * 2 > 1

    print("PASS_INDEPENDENT_ALGEBRA", {
        "simultaneous_witness": True,
        "capacity_sign_grid": True,
        "endpoint_grid": True,
    })


if __name__ == "__main__":
    main()
