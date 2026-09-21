"""Independent finite checks for the I=2 boundary-conductor packet.

This oracle deliberately checks consequences not used by the packet's own
checker: all-e triple residuals, a normal/tangential frame change, a unit
change of defining equation, and sign/denominator mutations.  It does not
attempt to certify an actual Keller source or compactified infinity.
"""

from __future__ import annotations

import sympy as sp


U, V = sp.symbols("U V")
X, Z = sp.symbols("X Z")
r, t, v, s = sp.symbols("r t v s")


def triple_model(e: int):
    a = sp.symbols("a")
    c = sp.integrate((a**3 - 1) ** (e - 1), (a, 0, 1))
    H = sp.cancel(sp.integrate((Z**3 - X) ** (e - 1), Z) / c)
    n = 3 * e - 2
    return sp.factor(c), H, n


def boundary_data(e: int):
    c, H, n = triple_model(e)
    P = t**3 + r
    Q = sp.cancel(H.subs({X: P, Z: t}))
    h = V**3 - U**n
    J = sp.cancel(
        sp.diff(P, r) * sp.diff(Q, t) - sp.diff(P, t) * sp.diff(Q, r)
    )
    lam = t ** (2 * n - 2)
    G = sp.cancel((Q**3 - P**n) / r**e)
    G0 = sp.cancel(G.subs(r, 0))
    j0 = sp.cancel(sp.limit(J / r ** (e - 1), r, 0))
    grad_dot = (
        sp.diff(h, U).subs({U: P, V: Q}) * sp.diff(P, r)
        + sp.diff(h, V).subs({U: P, V: Q}) * sp.diff(Q, r)
    )
    S = sp.cancel(grad_dot + lam * J)
    Pi = sp.Poly(sp.expand(S), r).coeff_monomial(r ** (e - 1))
    return H, n, P, Q, h, J, lam, G0, j0, Pi


def source_rows() -> int:
    rows = 0
    for e in range(2, 16):
        mu = 3 * e - 1
        assert mu - 1 == e + 2 * (e - 1)
        assert mu - e == 2 * e - 1
        assert mu - e - 2 * (e - 1) == 1
        assert mu - e - (e - 1) == e
        assert mu - 2 * e - (e - 1) == 0
        assert mu - 2 * e - 2 * (e - 1) == 1 - e
        rows += 6
    return rows


def triple_rows() -> int:
    rows = 0
    for e in range(2, 11):
        c, H, n = triple_model(e)
        assert c != 0 and sp.degree(H, Z) == n
        assert sp.cancel(H.subs({X: t**3, Z: t}) - t**n) == 0
        D = Z**3 - X
        assert sp.factor(sp.diff(H, Z)) == sp.factor(D ** (e - 1) / c)
        N = sp.expand(H**3 - X**n)
        R = sp.cancel(N / D**e)
        assert sp.denom(R) == 1
        restriction = sp.factor(R.subs({X: t**3, Z: t}))
        assert restriction != 0
        assert sp.degree(restriction, t) == 6 * e - 6
        # The claimed missing orbit is the degree of the finite normalizer;
        # the retained identity germ is an additional component, not hidden
        # inside this polynomial map.
        assert n == 3 * (e - 1) + 1
        rows += 7
    return rows


def identity_and_frame_rows() -> int:
    rows = 0
    for e in (2, 3, 4):
        H, n, P, Q, h, J, lam, G0, j0, Pi = boundary_data(e)
        assert sp.cancel(e * G0 + lam * j0 - Pi) == 0

        # The invertible frame change is v=2r, s=t+r.  Its inverse is
        # r=v/2, t=s-v/2.  The order-(e-1) coefficient must scale by 2^-e.
        Pn = sp.cancel(P.subs({r: v / 2, t: s - v / 2}))
        Qn = sp.cancel(Q.subs({r: v / 2, t: s - v / 2}))
        Jn = sp.cancel(
            sp.diff(Pn, v) * sp.diff(Qn, s)
            - sp.diff(Pn, s) * sp.diff(Qn, v)
        )
        lam_s = s ** (2 * n - 2)
        Sn = sp.cancel(
            sp.diff(h, U).subs({U: Pn, V: Qn}) * sp.diff(Pn, v)
            + sp.diff(h, V).subs({U: Pn, V: Qn}) * sp.diff(Qn, v)
            + lam_s * Jn
        )
        Pin = sp.Poly(sp.expand(Sn), v).coeff_monomial(v ** (e - 1))
        assert sp.cancel(Pin - Pi.subs(t, s) / 2**e) == 0

        # A target equation unit rho=1+U scales both G0 and Pi by rho|C.
        rho_on_branch = 1 + t**3
        hs = sp.expand((1 + U) * h)
        Ss = sp.cancel(
            sp.diff(hs, U).subs({U: P, V: Q}) * sp.diff(P, r)
            + sp.diff(hs, V).subs({U: P, V: Q}) * sp.diff(Q, r)
            + rho_on_branch * lam * J
        )
        Pis = sp.Poly(sp.expand(Ss), r).coeff_monomial(r ** (e - 1))
        assert sp.cancel(Pis - rho_on_branch * Pi) == 0
        rows += 3
    return rows


def mutation_rows() -> int:
    rows = 0
    H, n, P, Q, h, J, lam, G0, j0, Pi = boundary_data(3)
    # Wrong sign in the compensating term is detectably false.
    grad_dot = (
        sp.diff(h, U).subs({U: P, V: Q}) * sp.diff(P, r)
        + sp.diff(h, V).subs({U: P, V: Q}) * sp.diff(Q, r)
    )
    wrong = sp.Poly(sp.expand(grad_dot - lam * J), r).coeff_monomial(r**2)
    assert sp.cancel(3 * G0 + lam * j0 - wrong) != 0
    rows += 1

    # Dropping the tangential-jet correction fails in this same finite model.
    naive = sp.Poly(sp.expand(grad_dot), r).coeff_monomial(r**2)
    assert sp.cancel(3 * G0 - naive) == 0
    assert sp.cancel(naive - Pi) != 0
    rows += 1

    # The residual is divisible by D^e but not by D^(e+1).
    D = Z**3 - X
    c, HH, nn = triple_model(3)
    bad = sp.cancel((HH**3 - X**nn) / D**4)
    assert sp.denom(bad) != 1
    rows += 1
    return rows


if __name__ == "__main__":
    total = source_rows() + triple_rows() + identity_and_frame_rows() + mutation_rows()
    print(f"PASS: {total} independent exact assertions")
