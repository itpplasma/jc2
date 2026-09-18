#!/usr/bin/env python3
"""Exact symbolic checks for the raw-fibre residue formulation of R27-A."""

import sympy as sp


def reciprocal_coefficients(C, r, phi, order):
    H = [None] * (order + 1)
    H[0] = sp.cancel(C ** (-r))
    for j in range(1, order + 1):
        forcing = sum(phi.get(nu, 0) * H[j - nu] for nu in range(1, j + 1))
        H[j] = sp.cancel(-forcing / C**r)
    return H


def main() -> None:
    X, tau, p = sp.symbols("X tau p")
    r = 2
    delta = 3
    C = (X - 1) * (X + 2)
    phi = {
        1: X + 1,
        2: X**2 - 2,
        3: X - p,
        4: X**2 + 1,
    }
    order = 7

    H = reciprocal_coefficients(C, r, phi, order)

    Phi = C**r + sum(phi.get(nu, 0) * tau**nu for nu in range(1, order + 1))
    direct = sp.series(1 / Phi, tau, 0, order + 1).removeO().expand()
    for j in range(order + 1):
        assert sp.simplify(H[j] - direct.coeff(tau, j)) == 0

    roots = [sp.Integer(1), sp.Integer(-2)]
    for j, Hj in enumerate(H):
        residues = [sp.residue(Hj, X, alpha) for alpha in roots]
        assert sp.simplify(sum(residues)) == 0

        num = sp.together(Hj).as_numer_denom()[0]
        degree_p = sp.Poly(num, p).degree()
        assert degree_p <= j // delta

    # j=0 is exactly the face residue from packet 06.
    for alpha in roots:
        assert sp.simplify(sp.residue(H[0], X, alpha) - sp.residue(1 / C**r, X, alpha)) == 0

    # The first parameter contribution is +p/C^(2r) at j=delta.
    p_coeff = sp.diff(H[delta], p)
    assert sp.simplify(p_coeff - C ** (-2 * r)) == 0

    print("raw fibre residue checks: PASS")


if __name__ == "__main__":
    main()
