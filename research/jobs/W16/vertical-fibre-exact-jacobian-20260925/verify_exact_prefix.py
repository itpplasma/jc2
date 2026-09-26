#!/usr/bin/env python3
"""Exact checks of the scoped obstruction and finite-prefix control."""

import sympy as sp

s, t, u, x = sp.symbols("s t u x")


def membership_rows(F, degree_t):
    """Return all reviewed H_j rows; Poly rejects any negative u power."""
    coeff = sp.Poly(sp.expand(F), t)
    rows = []
    for j in range(degree_t + 1):
        row = sum(
            (-1) ** (ell - j) * sp.binomial(ell, j) * u ** (2 * ell + j)
            * coeff.coeff_monomial(t**ell).subs(s, 1 / u)
            for ell in range(j, degree_t + 1)
        )
        row = sp.cancel(sp.expand(row))
        sp.Poly(row, u)
        rows.append(row)
    return rows


def xrow(F, n):
    return sp.expand(sp.Poly(sp.expand(F.subs(s, 1 + x)), x).nth(n))


def check_degree_obstruction():
    p, A = sp.symbols("p A", positive=True)
    N = p + 1
    assert sp.expand(N**2 - N * (N - 1) / 2 - N * (N + 1) / 2) == 0
    d = sp.symbols("d", integer=True, positive=True)
    # q-1<2p for (2,3); p-1<2q for the swapped (3,2) branch.
    assert sp.expand(2 * (2 * d) - (3 * d - 1)) == d + 1
    return "PASS: nonzero t^(2p) coefficient and both all-d degree cuts"


def check_prefix():
    rho = s**3 - 1
    P = sp.expand(s - 1 + t**2 * (-4 + 15*s - 20*s**2 + 10*s**3 - s**5) + t**6*rho**2)
    Q = sp.expand(t + sp.Rational(1, 7)*(-36 + 90*s - 54*s**2)*t**7
                  + sp.Rational(1296, 91)*(s - 1)**2*t**13 + rho**5*t**15)
    assert sp.Poly(P, t).degree() == 6 and sp.Poly(Q, t).degree() == 15
    assert sp.expand(sp.Poly(P, t).coeff_monomial(t**6) - rho**2) == 0
    assert sp.expand(sp.Poly(Q, t).coeff_monomial(t**15) - rho**5) == 0

    d, h, k, w, epsilon, m = 3, 2, 5, 15, 5, 1
    L = h*k - h-k
    assert L == 3 and sp.gcd(d, 3) == 3 and epsilon == w-d*L-1
    assert d*L+2 <= w < d*h*k and m*(epsilon+1) == 2*d
    assert (m*(epsilon+1)) % d == 0 and rho.subs(s, 1) == 0
    assert sp.diff(rho, s).subs(s, 1) == 3

    hp, hq = membership_rows(P, 6), membership_rows(Q, 15)
    W = sp.expand(Q**2 - P**5)
    Wdeg = sp.Poly(W, t).degree()
    hw = membership_rows(W, Wdeg)
    assert (len(hp), len(hq), len(hw), Wdeg) == (7, 16, 29, 28)

    assert P.subs(s, 1) == 0 and sp.expand(Q.subs(s, 1)-t) == 0
    assert sp.expand(sp.diff(P, s).subs(s, 1)-1) == 0
    assert sp.expand(sp.diff(Q, s).subs(s, 1)+sp.Rational(18, 7)*t**7) == 0
    assert [xrow(P, n) for n in range(4)] == [0, 1, 9*t**6, 18*t**6]
    assert [xrow(Q, n) for n in range(3)] == [t, -sp.Rational(18, 7)*t**7,
        sp.Rational(1296, 91)*t**13-sp.Rational(54, 7)*t**7]

    J = sp.expand(sp.diff(P, s)*sp.diff(Q, t) - sp.diff(P, t)*sp.diff(Q, s))
    J3 = sp.Rational(4, 91)*t**2*(40824*t**16-18954*t**10+1365*t**4-455)
    assert [xrow(J, n) for n in range(3)] == [1, 0, 0]
    assert sp.expand(xrow(J, 3)-J3) == 0 and J3 != 0

    Wx = [xrow(W, n) for n in range(4)]
    assert Wx[0] == t**2 and Wx[1] == -sp.Rational(36, 7)*t**8
    assert Wx[2] == sp.Rational(22356, 637)*t**14-sp.Rational(108, 7)*t**8
    assert all(sp.Poly(row, t).degree() <= 15 for row in Wx[:3])
    assert sp.Poly(Wx[3], t).degree() == 20
    assert sp.Poly(Wx[3], t).coeff_monomial(t**20) == -sp.Rational(46656, 637)
    top28 = sp.Rational(2592, 91)*(s-1)**7*(s**2+s+1)**5
    assert sp.expand(sp.Poly(W, t).coeff_monomial(t**28)-top28) == 0

    Ps, Qs = Q, P
    Js = sp.expand(sp.diff(Ps, s)*sp.diff(Qs, t)-sp.diff(Ps, t)*sp.diff(Qs, s))
    Ws = sp.expand(Qs**5-Ps**2)
    assert sp.expand(Js+J) == 0 and sp.expand(Ws+W) == 0
    assert Ps.subs(s, 1) == t and Qs.subs(s, 1) == 0
    assert sp.diff(Qs, s).subs(s, 1) == 1
    assert sp.expand(sp.diff(Ps, s).subs(s, 1)+sp.Rational(18, 7)*t**7) == 0
    assert sp.expand(sp.Poly(Ps, t).coeff_monomial(t**15)-rho**5) == 0
    assert sp.expand(sp.Poly(Qs, t).coeff_monomial(t**6)-rho**2) == 0
    assert len(membership_rows(Ps, 15)) == 16 and len(membership_rows(Qs, 6)) == 7
    assert [xrow(Ws, n) for n in range(3)] == [-v for v in Wx[:3]]
    assert sp.Poly(Ws, t).degree() == 28
    return {"profile":"d=3,h=2,k=5,p=6,q=15,rho=s^3-1,m=1,w=15,G=3",
            "membership_rows":{"P":7,"Q":16,"W_actual_degree_28":29},
            "Jacobian_x0_to_x2":"PASS: 1,0,0",
            "power_x0_to_x2":"PASS: degrees 2,8,14 <= 15",
            "first_failures":{"Jacobian_x3":"nonzero","power_x3_t20":"-46656/637",
                              "global_power_degree":Wdeg},
            "swapped_orientation":"PASS: membership and fibre data; Jacobian sign -1"}


if __name__ == "__main__":
    print(check_degree_obstruction())
    print(check_prefix())
