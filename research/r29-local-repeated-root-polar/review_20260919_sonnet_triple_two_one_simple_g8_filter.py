#!/usr/bin/env sage
"""Cross-model independent review script (Sonnet) for
R29_Q3_TRIPLE_TWO_ONE_SIMPLE_G8_FILTER.

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

Run with `sage review_20260919_sonnet_triple_two_one_simple_g8_filter.py`.

Independently recomputes the next contact coefficient (g8) with a
from-scratch Sage Newton-Puiseux engine (no sympy, no reuse of the
checker's code), on the exceptional `H5=0` branch of the `[3,2,1]`
simple-zero chart:

* g8, as a polynomial in C2 after clearing by the stated denominator
  256 h^27 q^11, is cubic with leading coefficient -256 h^15 m^2 q^7
  (confirmed at random rational instances by exact finite differences,
  a different extraction technique from the checker's symbolic
  `coeff_monomial`);
* the resultant Res_C2(P6,P7) (P6, P7 the cleared g6, g7 numerators) is
  independently reconstructed by Lagrange interpolation of exact values
  and Sage's own `resultant()` (a different algorithm/codebase from the
  checker's sympy computation), and its h-adic valuation at a fixed
  generic instance is exactly 21, matching the claimed prefactor
  576 h^21 m^3 q^10;
* `gcd(R67,J5)=1` is tested at three random rational points constrained
  to J5=0 (J5 is linear in b, so this locus is parametrized exactly):
  Res_C2(P6,P7) is confirmed nonzero at all three, which is precisely the
  content of "no common zero on the J5=0 locus, up to the manifestly
  nonzero-on-the-legal-locus prefactor." This is instance evidence, not a
  full symbolic Groebner/saturation proof of the coprimality claim (the
  full R67, R69 are 100+-term multivariate polynomials and were not
  independently re-derived at full symbolic generality); see the review
  file for the resulting scope note.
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

    # g8 cubic leading coefficient on the H5=0 branch.
    for h, q, c, b, m in [(QQ(2), QQ(3), QQ(5), QQ(7), QQ(11)), (QQ(-1), QQ(4), QQ(2), QQ(-3), QQ(5))]:
        C1v = C1_h5(b, h, m, q)
        d0v = d0_forced(C1v, b, c, h, m, q)
        vals = {}
        for C2v in [QQ(0), QQ(1), QQ(2), QQ(3)]:
            F, G = build_FG(h, q, c, m, b, C0f(h, m, q), C1v, C2v, d0v)
            g = smooth_branch_g(F, G, 8)
            vals[C2v] = g[8]
        d1, d2, d3 = vals[1] - vals[0], vals[2] - vals[1], vals[3] - vals[2]
        dd1, dd2 = d2 - d1, d3 - d2
        ddd = dd2 - dd1
        a3 = ddd / 6
        check(f"g8 [C2^3] (H5=0) h={h}", a3, -256 * h ** 15 * m ** 2 * q ** 7 / (256 * h ** 27 * q ** 11), results)

    # Resultant Res_C2(P6,P7) at three random points constrained to J5=0.
    for h, q, c, m in [(QQ(2), QQ(3), QQ(5), QQ(11)), (QQ(-1), QQ(4), QQ(2), QQ(5)),
                        (QQ(3), QQ(2), QQ(-1), QQ(7))]:
        b = b_on_J5_zero(c, h, m, q)
        check(f"J5=0 at chosen b h={h}", J5_formula(b, c, h, m, q), 0, results)
        C1v = C1_h5(b, h, m, q)
        d0v = d0_forced(C1v, b, c, h, m, q)
        g6p = Pn_poly_in_C2(h, q, c, b, m, C1v, d0v, 6, 2)
        g7p = Pn_poly_in_C2(h, q, c, b, m, C1v, d0v, 7, 2)
        P6 = 32 * h ** 19 * q ** 7 * g6p
        P7 = 64 * h ** 23 * q ** 9 * g7p
        res67 = P6.resultant(P7)
        check(f"Res(P6,P7) != 0 on J5=0 (gcd(R67,J5)=1 witness) h={h}", res67 != 0, True, results)

    # h-adic valuation of the resultant prefactor at one generic instance.
    Rh = PolynomialRing(QQ, 'h')
    hh = Rh.gen()
    Fh = Frac(Rh)
    Rb2 = PolynomialRing(Fh, ['t2', 's2'])
    t2, s2 = Rb2.gens()
    Ru2 = PolynomialRing(Fh, 'u2')
    u2 = Ru2.gen()

    def build_FG_h(q, c, m, b, C0loc, C1loc, C2loc, d0):
        a = c - hh
        d = c + q
        A0 = Ru2((u2 - a) ** 3 * (u2 - c) ** 2 * (u2 - d))
        co = A0.list()
        a2, a3, a4, a5 = co[2], co[3], co[4], co[5]
        B0 = m * (u2 - c) + b * (u2 - c) ** 2
        fixed = -2 * a4 * u2 ** 3 - 2 * a5 * u2 ** 4 - 2 * u2 ** 5
        K0 = fixed(c)
        K1 = fixed.derivative()(c)
        K2 = fixed.derivative().derivative()(c) / 2
        Q0, Q1, Q2 = C0loc - K0, C1loc - K1, C2loc - K2
        cc2 = Q2
        cc1 = Q1 - 2 * cc2 * c
        cc0 = Q0 - cc1 * c - cc2 * c ** 2
        C0p = cc0 + cc1 * u2 + cc2 * u2 ** 2 - 2 * a4 * u2 ** 3 - 2 * a5 * u2 ** 4 - 2 * u2 ** 5
        D0p = d0 - b * u2
        E0p = u2 ** 4 + a5 * u2 ** 3 + a4 * u2 ** 2 - (cc2 + a3) * u2 - (cc1 + a2)

        def to_t(P):
            return Rb2(Ru2(P)(t2 + c))

        A0t, B0t, C0t, D0t, E0t = to_t(A0), to_t(B0), to_t(C0p), to_t(D0p), to_t(E0p)
        Psi = A0t + s2 * B0t + s2 ** 2 * C0t + s2 ** 3 * D0t + s2 ** 4 * E0t
        Fp = Psi.derivative(t2)
        Gp = 4 * Psi - s2 * Psi.derivative(s2)
        return Fp, Gp

    def smooth_branch_g_h(Fp, Gp, order):
        Ft0 = Fp.derivative(t2)(t2=0, s2=0)
        tcoef = [Fh(0)] * (order + 1)
        for n in range(1, order + 1):
            Tpref = sum(tcoef[k] * s2 ** k for k in range(1, n))
            Rn = Rb2(Fp(t2=Tpref, s2=s2)).coefficient({s2: n})
            tcoef[n] = -Rn / Ft0
        Tfull = sum(tcoef[k] * s2 ** k for k in range(1, order + 1))
        Gval = Rb2(Gp(t2=Tfull, s2=s2))
        return {n: Gval.coefficient({s2: n}) for n in range(0, order + 1)}

    q0, c0, m0, b0 = QQ(3), QQ(5), QQ(11), QQ(7)
    C1v = (-4 * b0 * hh * m0 * q0 + 4 * hh ** 7 * q0 ** 3 - 3 * hh * m0 ** 2 + 9 * m0 ** 2 * q0) / (4 * hh ** 4 * q0 ** 2)
    d0v = (-C1v * m0 / (2 * hh ** 3 * q0) + b0 * c0 - b0 * m0 ** 2 / (4 * hh ** 6 * q0 ** 2)
           - m0 ** 3 / (8 * hh ** 6 * q0 ** 3) + 3 * m0 ** 3 / (8 * hh ** 7 * q0 ** 2))
    Rc2 = PolynomialRing(Fh, 'X')

    def Pn_poly_h(n, deg):
        pts = [QQ(k) for k in range(deg + 1)]
        yvals = []
        for C2v in pts:
            Fp, Gp = build_FG_h(q0, c0, m0, b0, -m0 ** 2 / (4 * hh ** 3 * q0), C1v, C2v, d0v)
            g = smooth_branch_g_h(Fp, Gp, n)
            yvals.append(g[n])
        return Rc2.lagrange_polynomial(list(zip(pts, yvals)))

    g6ph = Pn_poly_h(6, 2)
    g7ph = Pn_poly_h(7, 2)
    P6h = 32 * hh ** 19 * q0 ** 7 * g6ph
    P7h = 64 * hh ** 23 * q0 ** 9 * g7ph
    resh = P6h.resultant(P7h)
    resnum = Fh(resh).numerator()
    val, poly = 0, resnum
    while poly % hh == 0:
        poly = poly // hh
        val += 1
    check("h-adic valuation of Res(P6,P7) numerator == 21", val, 21, results)

    print("ALL PASS" if all(results) else "SOME FAILED")
    assert all(results)


main()
