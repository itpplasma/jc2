#!/usr/bin/env python3
"""Exact replay of the bounded q=3 [3,3] linked-band local norm control.

This checks the displayed retained-prefix coefficient image, the packet-local
quotient B(0)=B(1)=0, the scaled finite-local leading rows, their exact
resultants, and representative generic/rank-drop controls.  It is not a
source-to-chart or Keller-pair proof and does not compute a raw global
resultant.
"""
from __future__ import annotations

import sympy as sp


z, s, t, q, X, Y = sp.symbols("z s t q X Y")
beta, gamma, delta = sp.symbols("beta gamma delta")
b2, c0, c1, c2, d0 = sp.symbols("b2 c0 c1 c2 d0")


def linked_bands() -> tuple[sp.Expr, ...]:
    """Return the note-60 bands after A=z^3*(z-1)^3 and I_< quotient."""
    A = z**3 * (z - 1)**3
    B = -z * (z - 1) * (
        -b2 + 2*beta*z**2 - 4*beta*z - 4*beta
        + 2*delta*z + 2*delta
    )
    C = (
        c0 + c1*z + c2*z**2 - 2*(3 + gamma)*z**3
        + 6*z**4 - 2*z**5
    )
    D = (
        d0 + (2*beta*gamma - b2)*z
        + 2*(-3*beta + delta)*z**2 + 2*beta*z**3
    )
    E = (
        z**4 - 3*z**3 + (3 + 2*gamma)*z**2
        + (beta**2 - c2 + 1)*z - c1 - 3*beta**2
        + 2*beta*delta + gamma**2
    )
    return A, B, C, D, E


def assert_support_and_quotient(A: sp.Expr, B: sp.Expr, C: sp.Expr,
                                 D: sp.Expr, E: sp.Expr) -> None:
    assert sp.factor(A - z**3*(z - 1)**3) == 0
    assert sp.factor(B.subs(z, 0)) == 0
    assert sp.factor(B.subs(z, 1)) == 0
    assert sp.degree(A, z) == 6
    assert sp.degree(B, z) <= 4
    assert sp.degree(C, z) == 5
    assert sp.degree(D, z) <= 3
    assert sp.degree(E, z) == 4

    r0 = sp.factor(sp.diff(B, z).subs(z, 0))
    r1 = sp.factor(sp.diff(B, z).subs(z, 1))
    assert r0 == -b2 - 4*beta + 2*delta
    assert r1 == b2 + 6*beta - 4*delta
    assert sp.factor(C.subs(z, 0) - c0) == 0
    assert sp.factor(
        C.subs(z, 1) - (c0 + c1 + c2 - 2*gamma - 2)
    ) == 0


def assert_generic_scaled_rows(Psi: sp.Expr, F: sp.Expr, G: sp.Expr,
                               B: sp.Expr, C: sp.Expr) -> tuple[sp.Expr, ...]:
    """Replay the t^2/t^3 local scaling at both separated triple roots."""
    r_values = []
    for alpha, a in ((0, -1), (1, 1)):
        f_scaled = sp.expand(F.subs({s: t**2, z: alpha + t*X}) / t**2)
        g_scaled = sp.expand(G.subs({s: t**2, z: alpha + t*X}) / t**3)
        r = sp.factor(sp.diff(B, z).subs(z, alpha))
        r_values.append(r)
        assert sp.factor(
            f_scaled.subs(t, 0) - (3*a*X**2 + r)
        ) == 0
        assert sp.factor(
            g_scaled.subs(t, 0) - (4*a*X**3 + 3*r*X)
        ) == 0

        raw_resultant = sp.factor(
            sp.resultant(3*a*X**2 + r, 4*a*X**3 + 3*r*X, X)
        )
        assert sp.factor(raw_resultant - 25*a**2*r**3) == 0
        local_leading = sp.factor(raw_resultant / (3*a)**3)
        assert sp.factor(
            local_leading - 25*r**3/(27*a)
        ) == 0
    return tuple(r_values)


def assert_rank_scaled_rows(F: sp.Expr, G: sp.Expr, B: sp.Expr,
                            C: sp.Expr) -> None:
    """Replay s=q, x=qY after imposing each derivative rank equation."""
    rank_substitutions = ((0, {b2: -4*beta + 2*delta}),
                          (1, {b2: -6*beta + 4*delta}))
    for alpha, rank_sub in rank_substitutions:
        f_scaled = sp.expand(
            F.subs({s: q, z: alpha + q*Y}).subs(rank_sub) / q**2
        )
        g_scaled = sp.expand(
            G.subs({s: q, z: alpha + q*Y}).subs(rank_sub) / q**2
        )
        a = -1 if alpha == 0 else 1
        c_alpha = sp.factor(C.subs(z, alpha).subs(rank_sub))
        b2nd = sp.diff(B, z, 2).subs(z, alpha).subs(rank_sub)
        c1st = sp.diff(C, z).subs(z, alpha).subs(rank_sub)
        expected_f = 3*a*Y**2 + b2nd*Y + c1st
        expected_g = 2*c_alpha
        assert sp.factor(f_scaled.subs(q, 0) - expected_f) == 0
        assert sp.factor(g_scaled.subs(q, 0) - expected_g) == 0

        raw_resultant = sp.factor(
            sp.resultant(expected_f, expected_g, Y)
        )
        # The second leading row is constant, so its norm is its square.
        assert sp.factor(raw_resultant - 4*c_alpha**2) == 0


def assert_lambda_and_controls(A: sp.Expr, B: sp.Expr, C: sp.Expr,
                               D: sp.Expr, E: sp.Expr) -> None:
    del A, D, E  # support and the remaining bands were checked above
    b1 = -b2 - 4*beta + 2*delta
    a3 = -1
    lam = sp.factor(
        d0 + b1 + beta*c2 + 2*beta*a3 - beta**3 - 2*gamma*delta
    )

    # Positive-dimensional generic survivor: r,c0,c1,c2 are free, with
    # r!=0 and d0!=r.  Use r=1,d0=2 as an exact representative.
    generic = {beta: 0, gamma: 0, delta: 0, b2: 1, d0: 2}
    assert sp.factor(lam.subs(generic) - 1) == 0
    assert sp.factor(B.subs(generic) - (z**2 - z)) == 0
    assert sp.factor(sp.diff(B, z).subs(generic).subs(z, 0) + 1) == 0
    assert sp.factor(sp.diff(B, z).subs(generic).subs(z, 1) - 1) == 0

    # Both-branch rank/zero control: lambda=1 and C(0)=1,C(1)=-1.
    zero_control = {
        beta: 0, gamma: 0, delta: 0, b2: 0,
        c0: 1, c1: 0, c2: 0, d0: 1,
    }
    assert sp.factor(lam.subs(zero_control) - 1) == 0
    assert sp.factor(B.subs(zero_control)) == 0
    assert sp.factor(C.subs(zero_control).subs(z, 0) - 1) == 0
    assert sp.factor(C.subs(zero_control).subs(z, 1) + 1) == 0

    # One-branch rank controls, both with nonzero lambda and C=1 on the
    # rank branch.  The other derivative is 2.
    rank0 = {
        beta: 1, gamma: 0, delta: 0, b2: -4,
        c0: 1, c1: 0, c2: 0, d0: 0,
    }
    rank1 = dict(rank0)
    rank1[b2] = -6
    assert sp.factor(lam.subs(rank0) + 3) == 0
    assert sp.factor(lam.subs(rank1) + 1) == 0
    assert sp.factor(sp.diff(B, z).subs(rank0).subs(z, 0)) == 0
    assert sp.factor(sp.diff(B, z).subs(rank0).subs(z, 1) - 2) == 0
    assert sp.factor(sp.diff(B, z).subs(rank1).subs(z, 1)) == 0
    assert sp.factor(sp.diff(B, z).subs(rank1).subs(z, 0) - 2) == 0
    assert sp.factor(C.subs(rank0).subs(z, 0) - 1) == 0
    assert sp.factor(C.subs(rank1).subs(z, 1) + 1) == 0


def main() -> int:
    A, B, C, D, E = linked_bands()
    assert_support_and_quotient(A, B, C, D, E)
    Psi = A + s*B + s**2*C + s**3*D + s**4*E
    F = sp.diff(Psi, z)
    G = 4*Psi - s*sp.diff(Psi, s)
    r_values = assert_generic_scaled_rows(Psi, F, G, B, C)
    assert_rank_scaled_rows(F, G, B, C)
    assert_lambda_and_controls(A, B, C, D, E)

    print("PASS q=3 [3,3] linked native local norm control")
    print("r0, r1:", r_values)
    print("generic norm coefficients: -25*r0^3/27, 25*r1^3/27")
    print("rank-drop norm coefficient: 4*C(alpha)^2")
    print("source/Keller adapter and U4 closure: OPEN")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
