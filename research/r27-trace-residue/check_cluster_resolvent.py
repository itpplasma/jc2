#!/usr/bin/env python3
"""Exact checks for R27 cluster resolvent and threshold-residue identities."""

import sympy as sp


def kummer_case(r: int, s: int) -> None:
    assert sp.gcd(r, s) == 1 and 1 < r < s
    z, p, D = sp.symbols("z p D")
    W = z**r - p
    Q = z**s
    domain = sp.QQ.frac_field(p, D)

    inv = sp.invert(Q - D, W, domain=domain)
    rem = sp.rem(sp.expand((Q - D) * inv), W, domain=domain)
    assert sp.simplify(rem - 1) == 0

    u0 = pow(s, -1, r)
    v0 = (1 - s * u0) // r
    expected = -p ** (s + v0 - 1) * D ** (u0 - 1) / (D**r - p**s)
    coeff = sp.Poly(inv, z).coeff_monomial(z ** (r - 1))
    assert sp.simplify(coeff - expected) == 0

    # Resultants are unchanged after reducing the second argument modulo the
    # monic first argument.  Do that explicitly: SymPy 1.14 can return the
    # wrong global sign for resultant(z**r-p, D-z**s, z) when s>r and some
    # parity combinations, although D-z**s and its remainder agree on every
    # root of W.  The reduced oracle is mathematically equivalent and stable.
    Qred = sp.rem(Q, W, z, domain=domain)
    norm = sp.resultant(W, D - Qred, z)
    assert sp.simplify(norm - (D**r - p**s)) == 0


def threshold_face_residue_control() -> None:
    X, z = sp.symbols("X z")

    # No zero root: every finite face residue must sum to zero.
    r = 3
    C = (X - 1) * (X + 2) ** 2 * (X - 4)
    roots = [(sp.Integer(1), 1), (sp.Integer(-2), 2), (sp.Integer(4), 1)]
    coeffs = []
    for alpha, mu in roots:
        Dloc = sp.cancel(C.subs(X, alpha + z) / z**mu)
        K = r * mu
        series = sp.series(Dloc ** (-r), z, 0, K).removeO().expand()
        coeff = series.coeff(z, K - 1)
        residue = sp.residue(1 / C**r, X, alpha)
        assert sp.simplify(coeff - residue) == 0
        coeffs.append(coeff)
    assert sp.simplify(sum(coeffs)) == 0

    # With a zero root: the nonzero-root aggregate is minus the zero-root residue.
    r = 2
    C = X**2 * (X - 1) * (X + 3)
    residues = [
        sp.residue(1 / C**r, X, sp.Integer(0)),
        sp.residue(1 / C**r, X, sp.Integer(1)),
        sp.residue(1 / C**r, X, sp.Integer(-3)),
    ]
    assert sp.simplify(sum(residues)) == 0
    assert sp.simplify(sum(residues[1:]) + residues[0]) == 0


def main() -> None:
    for pair in [(2, 3), (3, 4), (3, 5), (4, 5), (5, 7)]:
        kummer_case(*pair)
    threshold_face_residue_control()
    print("cluster resolvent checks: PASS")


if __name__ == "__main__":
    main()
