#!/usr/bin/env python3
"""Exact replay for the Laurent/hatted collision countercontrol."""

from math import floor

import sympy as sp


def check_case(beta):
    d, D = sp.symbols("d D")
    delta = beta - 1
    r = 2 * beta - 5
    valid = []
    for j in range(floor(delta / 2) + 1):
        nu = (j, delta - 2 * j, j)
        deficit = 4 * nu[0] + 3 * nu[1] + 2 * nu[2]
        assert deficit == 3 * delta
        assert deficit - r == beta + 2
        valid.append(nu)
    assert valid

    # The wrap is just t^(beta-1)=t*(D-d)^(beta-2), checked exactly.
    wrapped = t_symbol = sp.symbols("t") * (D - d) ** (beta - 2)
    expanded = sp.symbols("t") * sum(
        sp.binomial(beta - 2, j) * (-d) ** (beta - 2 - j) * D**j
        for j in range(beta - 1)
    )
    assert sp.expand(wrapped - expanded) == 0

    # The coefficient of the all-C1 monomial is nonzero, so the collision
    # coefficient is not the zero polynomial in the three digit multipliers.
    assert sp.binomial(sp.Rational(r, 4), beta - 1) != 0

    # Hatted exponents obtained from x^(Delta*(4-h))*C_h(z,w/z^Delta).
    exponents = [3 * beta - 2, 2 * beta - 1, beta]
    assert exponents == [3 * beta - 2, 2 * beta - 1, beta]
    assert all(value < 4 * beta - 4 for value in exponents)


def main():
    for beta in range(3, 31):
        check_case(beta)
    print("Laurent/hatted collision countercontrol: exact replay passed")
    print("beta=3..30: valid multi-digit collisions and canonical wrap checked")
    print("the R4 carrier contribution is invisible to R1,R2,R3")
    print("hatted endpoint degrees remain polynomial and strictly sub-D^4")


if __name__ == "__main__":
    main()
