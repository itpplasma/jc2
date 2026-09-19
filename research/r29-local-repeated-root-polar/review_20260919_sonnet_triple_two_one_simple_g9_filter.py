#!/usr/bin/env sage
"""Cross-model independent review script (Sonnet) for
R29_Q3_TRIPLE_TWO_ONE_SIMPLE_G9_FILTER.

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

Run with `sage review_20260919_sonnet_triple_two_one_simple_g9_filter.py`.

Independently recomputes the next contact coefficient (g9) with a
from-scratch Sage Newton-Puiseux engine (no sympy, no reuse of the
checker's code), on the exceptional `H5=0` branch of the `[3,2,1]`
simple-zero chart:

* g9, as a polynomial in C2 after clearing by the stated denominator
  2048 h^31 q^13, is cubic with leading coefficient
  -1280 h^15 m^2 q^7 (4bhq+7hm-21mq) (confirmed at random rational
  instances by exact finite differences, a different extraction
  technique from the checker's symbolic `coeff_monomial`);
* the resultant Res_C2(P6,P9) (P6, P9 the cleared g6, g9 numerators,
  reconstructed by Lagrange interpolation) is computed with Sage's own
  `resultant()`, a different algorithm/codebase from the checker's sympy
  computation; `gcd(R69,J5)=1` is tested at three random rational points
  constrained to J5=0 (J5 is linear in b, so this locus is parametrized
  exactly), and Res_C2(P6,P9) is confirmed nonzero at all three. This is
  instance evidence for the coprimality claim, not a full symbolic
  Groebner/saturation proof (R69 has 2073 terms in five variables and was
  not independently re-derived at full symbolic generality); see the
  review file for the resulting scope note.
"""

Rb = PolynomialRing(QQ, ['t', 's'])
t, s = Rb.gens()


def build_FG(h, q, c, m, b, C0loc, C1loc, C2loc, d0):
    Ru = PolynomialRing(QQ, 'u')
    u = Ru.gen()
    a = c - h
    d = c + q
    A0 = Ru((u - a) ** 3 * (u - c) ** 2 * (u - d))
    co = A0.list()
    a2, a3, a4, a5 = co[2], co[3], co[4], co[5]
    B0 = m * (u - c) + b * (u - c) ** 2
    fixed = -2 * a4 * u ** 3 - 2 * a5 * u ** 4 - 2 * u ** 5
    K0 = fixed(c)
    K1 = fixed.derivative()(c)
    K2 = fixed.derivative().derivative()(c) / 2
    Q0, Q1, Q2 = C0loc - K0, C1loc - K1, C2loc - K2
    cc2 = Q2
    cc1 = Q1 - 2 * cc2 * c
    cc0 = Q0 - cc1 * c - cc2 * c ** 2
    C0p = cc0 + cc1 * u + cc2 * u ** 2 - 2 * a4 * u ** 3 - 2 * a5 * u ** 4 - 2 * u ** 5
    D0p = d0 - b * u
    E0p = u ** 4 + a5 * u ** 3 + a4 * u ** 2 - (cc2 + a3) * u - (cc1 + a2)

    def to_t(P):
        return Rb(Ru(P)(t + c))

    A0t, B0t, C0t, D0t, E0t = to_t(A0), to_t(B0), to_t(C0p), to_t(D0p), to_t(E0p)
    Psi = A0t + s * B0t + s ** 2 * C0t + s ** 3 * D0t + s ** 4 * E0t
    F = Psi.derivative(t)
    G = 4 * Psi - s * Psi.derivative(s)
    return F, G


def smooth_branch_g(F, G, order):
    Ft0 = F.derivative(t)(t=0, s=0)
    assert Ft0 != 0
    tcoef = [QQ(0)] * (order + 1)
    for n in range(1, order + 1):
        Tpref = sum(tcoef[k] * s ** k for k in range(1, n))
        Rn = Rb(F(t=Tpref, s=s)).coefficient({s: n})
        tcoef[n] = -Rn / Ft0
    Tfull = sum(tcoef[k] * s ** k for k in range(1, order + 1))
    Gval = Rb(G(t=Tfull, s=s))
    return {n: Gval.coefficient({s: n}) for n in range(0, order + 1)}


def check(desc, got, expect, results):
    ok = got == expect
    print(("PASS " if ok else "FAIL ") + desc + f"  got={got} expect={expect}")
    results.append(ok)


def C0f(h, m, q):
    return -m ** 2 / (4 * h ** 3 * q)


def C1_h5(b, h, m, q):
    return (-4 * b * h * m * q + 4 * h ** 7 * q ** 3 - 3 * h * m ** 2 + 9 * m ** 2 * q) / (4 * h ** 4 * q ** 2)


def d0_forced(C1, b, c, h, m, q):
    return (-C1 * m / (2 * h ** 3 * q) + b * c - b * m ** 2 / (4 * h ** 6 * q ** 2)
            - m ** 3 / (8 * h ** 6 * q ** 3) + 3 * m ** 3 / (8 * h ** 7 * q ** 2))


def J5_formula(b, c, h, m, q):
    return (8 * b * h ** 15 * q ** 5 + 32 * c ** 3 * h ** 12 * m * q ** 4 - 48 * c ** 2 * h ** 13 * m * q ** 4
            + 16 * c ** 2 * h ** 12 * m * q ** 5 + 8 * c ** 2 * h ** 6 * m ** 3 * q ** 2
            - 24 * c * h ** 7 * m ** 3 * q ** 2 + 8 * c * h ** 6 * m ** 3 * q ** 3
            + 4 * h ** 15 * m * q ** 4 - 12 * h ** 14 * m * q ** 5 - 3 * h * m ** 5 + m ** 5 * q)


def b_on_J5_zero(c, h, m, q):
    rest = J5_formula(QQ(0), c, h, m, q)
    return -rest / (8 * h ** 15 * q ** 5)


def Pn_poly_in_C2(h, q, c, b, m, C1, d0, n, deg):
    Rc = PolynomialRing(QQ, 'X')
    pts = [QQ(k) for k in range(deg + 1)]
    yvals = []
    for C2v in pts:
        F, G = build_FG(h, q, c, m, b, C0f(h, m, q), C1, C2v, d0)
        g = smooth_branch_g(F, G, n)
        yvals.append(g[n])
    return Rc.lagrange_polynomial(list(zip(pts, yvals)))


def main():
    results = []

    # g9 cubic leading coefficient on the H5=0 branch.
    for h, q, c, b, m in [(QQ(2), QQ(3), QQ(5), QQ(7), QQ(11)), (QQ(-1), QQ(4), QQ(2), QQ(-3), QQ(5))]:
        C1v = C1_h5(b, h, m, q)
        d0v = d0_forced(C1v, b, c, h, m, q)
        vals = {}
        for C2v in [QQ(0), QQ(1), QQ(2), QQ(3)]:
            F, G = build_FG(h, q, c, m, b, C0f(h, m, q), C1v, C2v, d0v)
            g = smooth_branch_g(F, G, 9)
            vals[C2v] = g[9]
        d1, d2, d3 = vals[1] - vals[0], vals[2] - vals[1], vals[3] - vals[2]
        dd1, dd2 = d2 - d1, d3 - d2
        ddd = dd2 - dd1
        a3 = ddd / 6
        expect = -1280 * h ** 15 * m ** 2 * q ** 7 * (4 * b * h * q + 7 * h * m - 21 * m * q) / (2048 * h ** 31 * q ** 13)
        check(f"g9 [C2^3] (H5=0) h={h}", a3, expect, results)

    # Resultant Res_C2(P6,P9) at three random points constrained to J5=0.
    for h, q, c, m in [(QQ(2), QQ(3), QQ(5), QQ(11)), (QQ(-1), QQ(4), QQ(2), QQ(5)),
                        (QQ(3), QQ(2), QQ(-1), QQ(7))]:
        b = b_on_J5_zero(c, h, m, q)
        check(f"J5=0 at chosen b h={h}", J5_formula(b, c, h, m, q), 0, results)
        C1v = C1_h5(b, h, m, q)
        d0v = d0_forced(C1v, b, c, h, m, q)
        g6p = Pn_poly_in_C2(h, q, c, b, m, C1v, d0v, 6, 2)
        g9p = Pn_poly_in_C2(h, q, c, b, m, C1v, d0v, 9, 3)
        P6 = 32 * h ** 19 * q ** 7 * g6p
        P9 = 2048 * h ** 31 * q ** 13 * g9p
        res69 = P6.resultant(P9)
        check(f"Res(P6,P9) != 0 on J5=0 (gcd(R69,J5)=1 witness) h={h}", res69 != 0, True, results)

    print("ALL PASS" if all(results) else "SOME FAILED")
    assert all(results)


main()
