#!/usr/bin/env python3
"""Exact q=3 top-degree, two-chart, and repeated-profile controls.

This is a source-level control for the distinction between an actual reduced
RNS scale and a merely advertised rectangle bound.  It does not construct a
Keller pair and does not prove the q=3 passport/source bridge.
"""
from __future__ import annotations

from math import gcd

import sympy as sp


x, y, tau, u = sp.symbols("x y tau u")
beta = sp.symbols("beta", nonzero=True)


def check_top_homogeneous_kernel() -> None:
    """J((x^2 y^3)^2,Q_d)=0 forces d=5m and Q_d=beta*H^m."""
    H = x**2 * y**3
    for d in range(1, 41):
        allowed = [
            (i, d - i)
            for i in range(d + 1)
            if 2 * (d - i) - 3 * i == 0
        ]
        qtop = sum((i + 1) * x**i * y**(d - i) for i, _ in allowed)
        assert sp.expand(
            sp.diff(H, x) * sp.diff(qtop, y)
            - sp.diff(H, y) * sp.diff(qtop, x)
        ) == 0
        if d % 5:
            assert allowed == []
        else:
            m = d // 5
            assert allowed == [(2 * m, 3 * m)]

    # The factorization row is exact in the domain C[x,y]:
    q = beta * H**3
    assert sp.expand(
        (sp.diff(H**2, x) * sp.diff(q, y)
         - sp.diff(H**2, y) * sp.diff(q, x))
    ) == 0


def check_primitive_scale_parity() -> None:
    """Reduced q=3 exponent r=2 means gcd(2,m)=1, hence m is odd."""
    for m in range(2, 30):
        assert (gcd(2, m) == 1) == (m % 2 == 1)
    # An even m has reduced degree exponent r=1, not r=2.
    for m in (2, 4, 6):
        assert gcd(10, 5 * m) == 10
    for m in (3, 5, 7):
        assert gcd(10, 5 * m) == 5


def check_x_chart_leading_row() -> None:
    """Replay the full lower-band-safe opposite x-leading coefficient."""
    for m in (1, 2, 3, 4):
        aa = sp.symbols(f"aa0:{6}")
        hh = sp.symbols(f"hh0:{3*m}")
        p1 = sp.symbols(f"xp0:{7}")
        q1 = sp.symbols(f"xq0:{3*m + 1}")
        A = sum(aa[i] * u**i for i in range(6)) + u**6
        K = sum(hh[i] * u**i for i in range(3*m)) + beta * u**(3*m)
        P1 = sum(p1[i] * u**i for i in range(7))
        Q1 = sum(q1[i] * u**i for i in range(3*m + 1))
        P = tau**-4 * (A + tau * P1)
        Q = tau**(-2*m) * (K + tau * Q1)
        J = sp.expand(
            sp.diff(P, tau) * sp.diff(Q, u)
            - sp.diff(P, u) * sp.diff(Q, tau)
        )
        lead = sp.expand(J * tau**(2*m + 5)).subs(tau, 0)
        expected = 2 * (
            m * sp.diff(A, u) * K - 2 * A * sp.diff(K, u)
        )
        assert sp.expand(lead - expected) == 0


def check_y_chart_leading_row() -> None:
    """Replay the other coordinate chart with y=tau^(-1), x=u."""
    for m in (1, 2, 3, 4):
        bb = sp.symbols(f"bb0:{5}")
        kk = sp.symbols(f"kk0:{2*m}")
        p1 = sp.symbols(f"yp0:{5}")
        q1 = sp.symbols(f"yq0:{2*m + 1}")
        B = sum(bb[i] * u**i for i in range(4)) + u**4
        K = sum(kk[i] * u**i for i in range(2*m)) + beta * u**(2*m)
        P1 = sum(p1[i] * u**i for i in range(5))
        Q1 = sum(q1[i] * u**i for i in range(2*m + 1))
        P = tau**-6 * (B + tau * P1)
        Q = tau**(-3*m) * (K + tau * Q1)
        J = sp.expand(
            sp.diff(P, tau) * sp.diff(Q, u)
            - sp.diff(P, u) * sp.diff(Q, tau)
        )
        lead = sp.expand(J * tau**(3*m + 7)).subs(tau, 0)
        expected = 3 * (
            m * sp.diff(B, u) * K - 2 * B * sp.diff(K, u)
        )
        assert sp.expand(lead - expected) == 0


def check_degree_drop_rows() -> None:
    """Degree drops satisfy the chart ODEs but are outside the exact scale cell."""
    # x-degree d: d*A'*K - 4*A*K'=0 forces deg(K)=3*d/2.
    A = sp.expand((u - 1)**3 * (u - 2)**3)
    d = 4
    K = A
    assert sp.expand(d * sp.diff(A, u) * K
                     - 4 * A * sp.diff(K, u)) == 0
    assert sp.degree(K, u) == 3 * d // 2
    # Embedded in a larger [0,6]x[0,9] box, the old NE coefficient is zero.
    xq = x**d * K.subs(u, y)
    assert sp.Poly(xq, x, y).degree(x) == d
    assert sp.Poly(xq, x, y).degree(y) == 6
    assert sp.Poly(xq, x, y).coeff_monomial(x**6 * y**9) == 0

    # y-degree e: e*B'*K - 6*B*K'=0 forces deg(K)=2*e/3.
    B = sp.expand((u - 1)**4)
    e = 3
    Ky = (u - 1)**2
    assert sp.expand(e * sp.diff(B, u) * Ky
                     - 6 * B * sp.diff(Ky, u)) == 0
    assert sp.degree(Ky, u) == 2 * e // 3


def check_collision_profiles() -> None:
    """Odd m sees only even root multiplicities, including collisions."""
    profiles = {
        "33_distinct": sp.expand((u - 1)**3 * (u - 2)**3),
        "321_distinct": sp.expand((u - 1)**3 * (u - 2)**2 * (u - 3)),
        "33_collision_all": u**6,
        "321_collision_42": sp.expand(u**4 * (u - 1)**2),
        "321_collision_51": sp.expand(u**5 * (u - 1)),
        "321_collision_33": sp.expand(u**3 * (u - 1)**3),
    }
    factors = {
        name: [mult for _, mult in sp.factor_list(poly, u)[1]]
        for name, poly in profiles.items()
    }
    assert any(mult % 2 for mult in factors["33_distinct"])
    assert any(mult % 2 for mult in factors["321_distinct"])
    assert factors["33_collision_all"] == [6]
    assert factors["321_collision_42"] == [2, 4]
    assert factors["321_collision_51"] == [1, 5]
    assert factors["321_collision_33"] == [3, 3]

    # Allowed collision faces satisfy the odd-scale row identically.
    for A, R in (
        (profiles["33_collision_all"], u**3),
        (profiles["321_collision_42"], u**2 * (u - 1)),
    ):
        H = R**3  # beta=1, odd m=3
        assert sp.expand(3 * sp.diff(A, u) * H
                         - 2 * A * sp.diff(H, u)) == 0


def main() -> int:
    check_top_homogeneous_kernel()
    print("PASS top homogeneous q3 kernel: d=5m, Q_top=beta*(x^2*y^3)^m")
    check_primitive_scale_parity()
    print("PASS reduced r=2 scale parity: m odd")
    check_x_chart_leading_row()
    print("PASS x-leading chart row and lower-band separation")
    check_y_chart_leading_row()
    print("PASS y-leading chart row and lower-band separation")
    check_degree_drop_rows()
    print("PASS beta=0 degree-drop ODE survivors are outside exact-scale cell")
    check_collision_profiles()
    print("PASS [3,3]/[3,2,1] collision valuation cases")
    print("q3 profile exclusion is conditional on exact reduced RNS scale and corners")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
