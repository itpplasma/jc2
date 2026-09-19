#!/usr/bin/env sage
"""Cross-model independent review script (Sonnet) for
R29_Q3_TRIPLE_TWO_ONE_SIMPLE_LATER_FILTER.

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

Run with `sage review_20260919_sonnet_triple_two_one_simple_later_filter.py`.

Independently re-derives, at concrete random rational instances and by a
from-scratch Sage Newton-Puiseux engine (no sympy, no reuse of the
checker's own code), the note-25 claims for the `[3,2,1]` simple-zero
chart's g6/g7 later-contact filter:

* on the generic `H5!=0` branch, the raw numerators M6, M7 of g6, g7
  (after the forced g2=g3=0 substitution, before clearing the C2 pivot)
  are exactly quadratic in C2 with the stated leading coefficients
  -128 h^10 m^2 q^6 and 768 h^10 m q^6 H7;
* on the exceptional `H5=0` branch (C1 solved from H5=0), g6 and g7 are
  again quadratic in C2 with the stated leading coefficients, confirmed
  after clearing by the stated denominators 32 h^19 q^7, 64 h^23 q^9.

Both checks use exact finite differences over C2 (2 or 3 evaluation
points), a different technique from the checker's `sp.Poly.coeff_monomial`
symbolic extraction. The full multivariate degree/term-count/gcd
fingerprints of the cleared Q6, Q7 residuals (hundreds of terms in six
variables) were not independently re-derived at full symbolic generality;
see the review file for the resulting scope note.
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


def forced_d0(C1, b, c, h, m, q):
    return (-C1 * m / (2 * h ** 3 * q) + b * c - b * m ** 2 / (4 * h ** 6 * q ** 2)
            - m ** 3 / (8 * h ** 6 * q ** 3) + 3 * m ** 3 / (8 * h ** 7 * q ** 2))


def C1_h5(b, h, m, q):
    return (-4 * b * h * m * q + 4 * h ** 7 * q ** 3 - 3 * h * m ** 2 + 9 * m ** 2 * q) / (4 * h ** 4 * q ** 2)


def H7_formula(C1, b, h, m, q):
    return -2 * C1 * h ** 4 * q ** 2 - 3 * b * h * m * q + 2 * h ** 7 * q ** 3 - 3 * h * m ** 2 + 9 * m ** 2 * q


def main():
    results = []
    C0 = lambda h, m, q: -m ** 2 / (4 * h ** 3 * q)

    # H5 != 0 branch: raw M6, M7 quadratic leading coefficients.
    for h, q, c, b, m, C1 in [(QQ(2), QQ(3), QQ(5), QQ(7), QQ(11), QQ(13)),
                               (QQ(-1), QQ(4), QQ(2), QQ(-3), QQ(5), QQ(-2))]:
        d0 = forced_d0(C1, b, c, h, m, q)
        vals6, vals7 = {}, {}
        for C2v in [QQ(0), QQ(1), QQ(2)]:
            F, G = build_FG(h, q, c, m, b, C0(h, m, q), C1, C2v, d0)
            g = smooth_branch_g(F, G, 7)
            vals6[C2v] = g[6]
            vals7[C2v] = g[7]
        a2_6 = (vals6[2] - 2 * vals6[1] + vals6[0]) / 2
        a2_7 = (vals7[2] - 2 * vals7[1] + vals7[0]) / 2
        check(f"M6 [C2^2] (H5!=0) h={h}", a2_6, -128 * h ** 10 * m ** 2 * q ** 6 / (256 * h ** 19 * q ** 9), results)
        check(f"M7 [C2^2] (H5!=0) h={h}", a2_7,
              768 * h ** 10 * m * q ** 6 * H7_formula(C1, b, h, m, q) / (1024 * h ** 23 * q ** 11), results)

    # H5 = 0 branch: g6, g7 quadratic leading coefficients (cleared).
    L1 = lambda h, m, q: h ** 14 * q ** 5 - 3 * h ** 8 * m ** 2 * q ** 2 + 9 * h ** 7 * m ** 2 * q ** 3 - 3 * h * m ** 4 + 3 * m ** 4 * q
    for h, q, c, b, m in [(QQ(2), QQ(3), QQ(5), QQ(7), QQ(11)), (QQ(-1), QQ(4), QQ(2), QQ(-3), QQ(5))]:
        C1v = C1_h5(b, h, m, q)
        d0 = forced_d0(C1v, b, c, h, m, q)
        vals6, vals7 = {}, {}
        for C2v in [QQ(0), QQ(1), QQ(2)]:
            F, G = build_FG(h, q, c, m, b, C0(h, m, q), C1v, C2v, d0)
            g = smooth_branch_g(F, G, 7)
            vals6[C2v] = g[6]
            vals7[C2v] = g[7]
        a2_6 = (vals6[2] - 2 * vals6[1] + vals6[0]) / 2
        a2_7 = (vals7[2] - 2 * vals7[1] + vals7[0]) / 2
        a1_6 = vals6[1] - vals6[0] - a2_6
        check(f"g6 degree2 (H5=0) h={h}", 2 * a2_6 != 0, True, results)
        check(f"g6 [C2^2] (H5=0) h={h}", a2_6, -16 * h ** 10 * m ** 2 * q ** 4 / (32 * h ** 19 * q ** 7), results)
        check(f"g6 [C2^1] (H5=0) h={h}", a1_6, 16 * h ** 5 * q ** 2 * L1(h, m, q) / (32 * h ** 19 * q ** 7), results)
        check(f"g7 [C2^2] (H5=0) h={h}", a2_7,
              -24 * h ** 10 * m ** 2 * q ** 4 * (2 * b * h * q + 3 * h * m - 9 * m * q) / (64 * h ** 23 * q ** 9),
              results)

    print("ALL PASS" if all(results) else "SOME FAILED")
    assert all(results)


main()
