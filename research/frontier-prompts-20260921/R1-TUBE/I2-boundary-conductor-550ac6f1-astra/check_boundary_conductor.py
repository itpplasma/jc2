"""Exact local checks for the I=2 boundary polar-tail packet.

This is a finite algebra oracle only.  It checks the displayed polar
coefficients, the source-count arithmetic, and the multiplicity-three local
normalizer for several e.  It does not certify a global Keller source.
"""

from __future__ import annotations

import sympy as sp


U, V, t, X, Z, r = sp.symbols("U V t X Z r")


def polar_lambda(h: sp.Expr, p: sp.Expr, q: sp.Expr) -> sp.Expr:
    """Return lambda from h_U=-lambda*q', h_V=lambda*p'."""
    hu = sp.diff(h, U).subs({U: p, V: q})
    hv = sp.diff(h, V).subs({U: p, V: q})
    dp = sp.diff(p, t)
    dq = sp.diff(q, t)
    candidates = []
    if dp != 0:
        candidates.append(sp.cancel(hv / dp))
    if dq != 0:
        candidates.append(sp.cancel(-hu / dq))
    assert candidates, "constant parametrization is not a branch"
    for value in candidates[1:]:
        assert sp.cancel(value - candidates[0]) == 0
    return sp.factor(candidates[0])


def check_polar_examples() -> int:
    rows = 0

    # Smooth branch, node branch, and smooth contact branch.
    cases = [
        (V, t, 0, 1),
        (U * V, t, 0, t),
        (V * (V - U**4), t, 0, -t**4),
    ]
    for h, p, q, expected in cases:
        assert sp.cancel(polar_lambda(h, p, q) - expected) == 0
        rows += 1

    # Multiplicity-two and multiplicity-three plane branches.
    for a in range(1, 6):
        h = V**2 - U ** (2 * a + 1)
        p, q = t**2, t ** (2 * a + 1)
        assert sp.cancel(polar_lambda(h, p, q) - t ** (2 * a)) == 0
        rows += 1
    for n in range(4, 10):
        if sp.gcd(3, n) != 1:
            continue
        h = V**3 - U**n
        p, q = t**3, t**n
        assert sp.cancel(polar_lambda(h, p, q) - t ** (2 * n - 2)) == 0
        rows += 1
    return rows


def source_count_rows() -> int:
    rows = 0
    for e in range(2, 11):
        mu = 3 * e - 1
        assert mu - 1 == e + 2 * (e - 1)
        assert mu - e == 2 * e - 1
        assert mu - e - (e - 1) * 2 == 1  # isolated triple
        assert mu - e - (e - 1) == e  # isolated double
        assert mu - 2 * e - (e - 1) == 0  # double + smooth
        assert mu - 2 * e - 2 * (e - 1) == 1 - e  # two bad branches
        rows += 5
    return rows


def check_triple_local_normalizer() -> int:
    rows = 0
    a = sp.symbols("a")
    for e in range(2, 8):
        c = sp.integrate((a**3 - 1) ** (e - 1), (a, 0, 1))
        H = sp.cancel(sp.integrate((Z**3 - X) ** (e - 1), Z) / c)
        assert sp.degree(H, Z) == 3 * e - 2
        assert sp.cancel(sp.diff(H, Z) - (Z**3 - X) ** (e - 1) / c) == 0
        assert sp.cancel(H.subs({X: t**3, Z: t}) - t ** (3 * e - 2)) == 0
        J = sp.diff(H, Z)
        assert sp.factor(J) == sp.factor((Z**3 - X) ** (e - 1) / c)

        h = V**3 - U ** (3 * e - 2)
        residual = sp.cancel((H**3 - X ** (3 * e - 2)) / (Z**3 - X) ** e)
        value = sp.factor(residual.subs({X: t**3, Z: t}))
        assert value != 0
        assert sp.degree(value, t) == 6 * e - 6
        lam = polar_lambda(h, t**3, t ** (3 * e - 2))
        assert sp.degree(lam, t) == 6 * e - 6
        rows += 7
    return rows


def check_polar_tail_identity() -> int:
    """Check e*G0=-lambda*j0+Pi in the genuine local finite model."""
    rows = 0
    a = sp.symbols("a")
    for e in range(2, 6):
        c = sp.integrate((a**3 - 1) ** (e - 1), (a, 0, 1))
        H = sp.cancel(sp.integrate((Z**3 - X) ** (e - 1), Z) / c)
        n = 3 * e - 2
        P = t**3 + r
        Q = sp.cancel(H.subs({X: P, Z: t}))
        h = V**3 - U**n
        J = sp.cancel(sp.diff(P, r) * sp.diff(Q, t) - sp.diff(P, t) * sp.diff(Q, r))
        j0 = sp.limit(J / r ** (e - 1), r, 0)
        G = sp.cancel((Q**3 - P**n) / r**e)
        G0 = sp.cancel(G.subs(r, 0))
        lam = polar_lambda(h, t**3, t**n)
        grad_dot = (
            sp.diff(h, U).subs({U: P, V: Q}) * sp.diff(P, r)
            + sp.diff(h, V).subs({U: P, V: Q}) * sp.diff(Q, r)
        )
        tail = sp.cancel(grad_dot + lam * J)
        Pi = sp.Poly(sp.expand(tail), r).coeff_monomial(r ** (e - 1))
        assert sp.cancel(e * G0 + lam * j0 - Pi) == 0
        rows += 1
    return rows


def deliberate_mutations() -> int:
    rows = 0
    # Wrong branch exponent: the conductor row must change.
    h = V**3 - U**4
    lam = polar_lambda(h, t**3, t**4)
    assert sp.degree(lam, t) == 6
    assert sp.degree(lam, t) != 4
    rows += 1

    # Wrong residual factor: the local finite control no longer divides.
    e = 3
    a = sp.symbols("a")
    c = sp.integrate((a**3 - 1) ** (e - 1), (a, 0, 1))
    H = sp.cancel(sp.integrate((Z**3 - X) ** (e - 1), Z) / c)
    bad = sp.cancel((H**3 - X ** (3 * e - 2)) / (Z**3 - X) ** (e + 1))
    assert sp.denom(bad) != 1
    rows += 1
    return rows


if __name__ == "__main__":
    total = (
        check_polar_examples()
        + source_count_rows()
        + check_triple_local_normalizer()
        + check_polar_tail_identity()
        + deliberate_mutations()
    )
    print(f"PASS: {total} exact local/source assertions")
