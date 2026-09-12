#!/usr/bin/env python3
"""Exact two-ended endpoint-regularity/Kummer-character countercontrol."""

import sympy as sp


def main() -> None:
    # A concrete member of the family: N=4, d=2, M=3, a=2.
    N, d, M, a = 4, 2, 3, 2
    x, y, Y, u, z = sp.symbols("x y Y u z")
    I = sp.I
    R = Y / (x - a) ** M

    # Exact deck character and all four projectors.
    deck = [sp.cancel(R.xreplace({Y: I**k * Y})) for k in range(N)]
    for j in range(N):
        proj = sp.cancel(
            sum(I ** (-j * k) * deck[k] for k in range(N)) / N
        )
        expected = R if j == 1 else 0
        assert sp.cancel(proj - expected) == 0

    # Complete zero fibre: every branch Y=omega*(1+x^8)^(1/4) is regular.
    omega = sp.symbols("omega", nonzero=True)
    zero_branch = omega * (1 + x**(N * d)) ** sp.Rational(1, N) / (x - a) ** M
    zero_series = sp.series(zero_branch, x, 0, 3).removeO()
    assert not any(term.as_powers_dict().get(x, 0) < 0 for term in sp.Add.make_args(zero_series))
    assert sp.limit(zero_branch, x, 0) == -omega / 8

    # Complete infinity fibre: u=1/x, Y=omega*u^-d*(1+u^8)^(1/4).
    infinity_branch = (
        omega
        * u ** (-d)
        * (1 + u ** (N * d)) ** sp.Rational(1, N)
        / (u ** (-1) - a) ** M
    )
    infinity_series = sp.series(infinity_branch, u, 0, M - d + 2).removeO().expand()
    assert infinity_series.coeff(u, M - d) == omega
    assert all(term.as_powers_dict().get(u, 0) >= 0 for term in sp.Add.make_args(infinity_series))

    # At x=a=2, Y^4=2^8+1=257, so Y is nonzero and the pole has order M.
    assert (a ** (N * d) + 1) == 257
    local = sp.cancel(R.subs(x, a + u))
    assert sp.limit(u**M * local, u, 0) == Y

    # Source lift x=z^3, Y fixed: the tail is source-invariant.
    source_R = R.subs(x, z**3)
    assert sp.cancel(source_R.subs(z, I * z) - source_R) != 0  # I is not a cube root
    omega3 = sp.exp(2 * sp.pi * sp.I / 3)
    assert sp.simplify(source_R.subs(z, omega3 * z) - source_R) == 0

    # Keller-compatible embedding: A=x, B=y, T=y+R.
    A, B, T = x, y, y + R
    assert sp.diff(A, x) * sp.diff(B, y) - sp.diff(A, y) * sp.diff(B, x) == 1
    assert sp.diff(A, x) * sp.diff(T, y) - sp.diff(A, y) * sp.diff(T, x) == 1
    assert sp.cancel(T.subs(Y, I * Y) - T - (I - 1) * R) == 0

    print("two-ended endpoint regularity countercontrol: exact replay passed")
    print("family: Y^4=x^8+1, R=Y/(x-2)^3")
    print("R regular on every point over x=0 and x=infinity; Pi_1(R)=R")
    print("affine pole: order 3 over x=2; J(x,y+R)=1")


if __name__ == "__main__":
    main()
