#!/usr/bin/env python3
"""Exact U4 replay for the retained-prefix native [2,2,2] compatibility.

This is a fixed separated repeated-root cell.  It proves an exact
coefficient-quotient identity for the first three contact rows; it does not
prove a global contact budget, a source bridge, or JC2.
"""

import sympy as s


z, beta, gamma, delta = s.symbols("z beta gamma delta")
b0, b1, b2 = s.symbols("b0 b1 b2")
c0, c1, c2 = s.symbols("c0 c1 c2")
d0 = s.symbols("d0")
ss, u2 = s.symbols("ss u2")


def contact_rows(A, B, C, D, alpha):
    """Return the first three Euler rows at a smooth double root."""
    a2 = s.diff(A, z, 2).subs(z, alpha) / 2
    assert a2 != 0
    u1 = -s.diff(B, z).subs(z, alpha) / (2 * a2)
    g1 = s.expand(3 * B.subs(z, alpha))
    g2 = s.expand(2 * C.subs(z, alpha)
                  - s.diff(B, z).subs(z, alpha) ** 2 / (2 * a2))
    g3 = s.expand(
        D.subs(z, alpha)
        + s.diff(C, z).subs(z, alpha) * u1
        + s.diff(B, z, 2).subs(z, alpha) * u1**2 / 2
        + s.diff(A, z, 3).subs(z, alpha) * u1**3 / 6
    )
    return g1, g2, g3


def direct_series_rows(A, B, C, D, alpha):
    """Independently extract the same rows from a truncated critical graph."""
    a2 = s.diff(A, z, 2).subs(z, alpha) / 2
    u1 = -s.diff(B, z).subs(z, alpha) / (2 * a2)
    u = u1*ss + u2*ss**2
    psi = A + ss*B + ss**2*C + ss**3*D
    critical = s.series(
        s.diff(psi, z).subs(z, alpha + u), ss, 0, 3
    ).removeO().expand()
    assert s.expand(critical.coeff(ss, 1)) == 0
    u2_value = s.solve(critical.coeff(ss, 2), u2)[0]
    phi = s.series(
        psi.subs(z, alpha + u).subs(u2, u2_value), ss, 0, 4
    ).removeO().expand()
    return (
        s.expand(3*phi.coeff(ss, 1)),
        s.expand(2*phi.coeff(ss, 2)),
        s.expand(phi.coeff(ss, 3)),
    )


def main():
    W = s.expand(z * (z - 1) * (z - 2))
    A = s.expand(W**2)
    # A = z^6 - 6 z^5 + 13 z^4 - 12 z^3 + 4 z^2.
    a3 = s.Poly(A, z).coeff_monomial(z**3)
    assert a3 == -12

    B = s.expand(
        b0 + b1*z + b2*z**2
        - 2 * (beta * (-6) + delta) * z**3
        - 2 * beta * z**4
    )
    C = s.expand(
        c0 + c1*z + c2*z**2
        - 2 * (13 + gamma) * z**3 + 12 * z**4 - 2 * z**5
    )
    D = s.expand(
        d0 + (2 * beta * gamma - b2) * z
        + 2 * (-6 * beta + delta) * z**2 + 2 * beta * z**3
    )

    lam = s.expand(
        d0 + b1 + beta*c2 + 2*beta*a3 - beta**3 - 2*gamma*delta
    )
    roots = (0, 1, 2)
    rows = [contact_rows(A, B, C, D, alpha) for alpha in roots]
    direct_rows = [direct_series_rows(A, B, C, D, alpha) for alpha in roots]
    assert all(
        all(s.expand(rows[i][j] - direct_rows[i][j]) == 0 for j in range(3))
        for i in range(3)
    )
    g1 = [row[0] for row in rows]
    g2 = [row[1] for row in rows]
    g3 = [row[2] for row in rows]

    # The two successive pivot blocks are fixed Vandermonde blocks.
    V = s.Matrix([[1, alpha, alpha**2] for alpha in roots])
    assert V.det() == 2
    assert [s.diff(A, z, 2).subs(z, alpha) / 2 for alpha in roots] == [4, 1, 4]

    pivot = {
        b0: 0,
        b1: 12*beta - 4*delta,
        b2: -22*beta + 6*delta,
        c0: 9*beta**2 - 6*beta*delta + delta**2,
        c1: -6*beta**2 + 2*beta*delta - 4*gamma - 8,
        c2: beta**2 + 6*gamma + 24,
    }
    assert all(s.expand(row.subs(pivot)) == 0 for row in g1)
    assert all(s.expand(row.subs(pivot)) == 0 for row in g2)

    residual = s.expand(
        d0 + 6*beta*gamma + 12*beta - 2*delta*gamma - 4*delta
    )
    assert all(s.factor(row.subs(pivot) - residual) == 0 for row in g3)
    assert s.expand(lam.subs(pivot) - residual) == 0

    # Independent coefficient-quotient replay: every g3-lambda has zero
    # remainder modulo the six earlier contact equations.
    ring_vars = (b0, b1, b2, c0, c1, c2, d0,
                 beta, gamma, delta)
    earlier = g1 + g2
    G = s.groebner(earlier, *ring_vars, order="lex")
    assert all(G.reduce(s.expand(row - lam))[1] == 0 for row in g3)

    # A legal control on the earlier-contact locus has lambda=12, so the
    # three next rows cannot vanish.  A separate positive-dimensional lambda=0
    # boundary is retained rather than incorrectly declared empty.
    legal_base = {beta: 1, gamma: 0, delta: 0, d0: 0}
    legal = {**legal_base,
             **{key: s.sympify(value).subs(legal_base)
                for key, value in pivot.items()}}
    assert s.expand(lam.subs(legal)) == 12
    assert all(s.expand(row.subs(legal)) == 12 for row in g3)

    boundary_base = {beta: 0, gamma: 0, delta: 0, d0: 0}
    boundary = {**boundary_base,
                **{key: s.sympify(value).subs(boundary_base)
                   for key, value in pivot.items()}}
    assert s.expand(lam.subs(boundary)) == 0
    assert all(s.expand(row.subs(boundary)) == 0 for row in g3)

    # Keep the identity literal: no residual or pivot parameter was inverted.
    print("PASS q=3 retained-prefix native [2,2,2] compatibility")
    print("fixed roots: 0, 1, 2; Vandermonde determinant: 2")
    print("quotient g3 rows: lambda, lambda, lambda")
    print("residual: d0 + 6*beta*gamma + 12*beta - 2*delta*gamma - 4*delta")
    print("legal control lambda: 12")
    print("lambda=0 boundary control: retained")


if __name__ == "__main__":
    main()
