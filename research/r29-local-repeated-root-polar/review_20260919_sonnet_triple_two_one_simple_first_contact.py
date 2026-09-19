#!/usr/bin/env sage
"""Cross-model independent review script (Sonnet) for
R29_Q3_TRIPLE_TWO_ONE_SIMPLE_FIRST_CONTACT.

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

Run with `sage review_20260919_sonnet_triple_two_one_simple_first_contact.py`.

Independently re-derives, at concrete random rational instances, the
note-23 / checker `check_triple_root_3_2_1_simple_zero_first_contact.py`
claims for the `ord_c B=1` (simple-zero) chart: g1=0, g2, g4=0, the exact
g3=-N3/(8h^7q^3) formula, the forced C0,d0 substitution solving g2=g3=0,
the g5 pivot g5=(K5*C2+R5_0)/(128h^15q^7) with K5=16h^5mq^3*H5, and the
shared-band (m=b*h) specialization of H5. Uses the same from-scratch Sage
Newton-Puiseux engine as the other q=3 [3,2,1] review scripts (no sympy,
no reuse of the checker's own convolution/compose code); the affine-in-C2
dependence of g5 is confirmed and its slope/intercept extracted by exact
finite differences at C2=0,1,2, which is a different technique from the
checker's own `sp.Poly(...).coeff_monomial` symbolic extraction.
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


def N3_formula(C1, b, c, h, m, q, d0):
    return (-4 * C1 * h ** 4 * m * q ** 2 + 8 * b * c * h ** 7 * q ** 3
            - 2 * b * h * m ** 2 * q - 8 * d0 * h ** 7 * q ** 3
            - h * m ** 3 + 3 * m ** 3 * q)


def forced_C0(m, h, q):
    return -m ** 2 / (4 * h ** 3 * q)


def forced_d0(C1, b, c, h, m, q):
    return (-C1 * m / (2 * h ** 3 * q) + b * c - b * m ** 2 / (4 * h ** 6 * q ** 2)
            - m ** 3 / (8 * h ** 6 * q ** 3) + 3 * m ** 3 / (8 * h ** 7 * q ** 2))


def H5_formula(C1, b, h, m, q):
    return -4 * C1 * h ** 4 * q ** 2 - 4 * b * h * m * q + 4 * h ** 7 * q ** 3 - 3 * h * m ** 2 + 9 * m ** 2 * q


def H5_shared(C1, b, h, q):
    return h ** 2 * (-4 * C1 * h ** 2 * q ** 2 - 3 * b ** 2 * h + 5 * b ** 2 * q + 4 * h ** 5 * q ** 3)


def main():
    results = []

    instances = [
        dict(h=QQ(2), q=QQ(3), c=QQ(5), m=QQ(7), b=QQ(-2), C0=QQ(4), C1=QQ(1), C2=QQ(0), d0=QQ(9)),
        dict(h=QQ(-1), q=QQ(4), c=QQ(2), m=QQ(-3), b=QQ(5), C0=QQ(-6), C1=QQ(2), C2=QQ(0), d0=QQ(-4)),
        dict(h=QQ(3), q=QQ(-2), c=QQ(1), m=QQ(2), b=QQ(1) / 3, C0=QQ(1) / 2, C1=QQ(-5), C2=QQ(0), d0=QQ(7) / 2),
    ]
    for inst in instances:
        h, q, c, m, b, C0, C1, C2, d0 = (inst[k] for k in ["h", "q", "c", "m", "b", "C0", "C1", "C2", "d0"])
        F, G = build_FG(h, q, c, m, b, C0, C1, C2, d0)
        g = smooth_branch_g(F, G, 5)
        check(f"g1=0 h={h}", g[1], 0, results)
        check(f"g4=0 h={h}", g[4], 0, results)
        check(f"g2 h={h}", g[2], (4 * C0 * h ** 3 * q + m ** 2) / (2 * h ** 3 * q), results)
        N3 = N3_formula(C1, b, c, h, m, q, d0)
        check(f"g3 h={h}", g[3], -N3 / (8 * h ** 7 * q ** 3), results)

    # Forced C0,d0 (from g2=g3=0) and the g5 pivot K5,H5.
    for h, q, c, m, b, C1 in [(QQ(2), QQ(3), QQ(5), QQ(7), QQ(-2), QQ(1)),
                               (QQ(-1), QQ(4), QQ(2), QQ(-3), QQ(5), QQ(2))]:
        C0 = forced_C0(m, h, q)
        d0 = forced_d0(C1, b, c, h, m, q)
        vals = {}
        for C2v in [QQ(0), QQ(1), QQ(2)]:
            F, G = build_FG(h, q, c, m, b, C0, C1, C2v, d0)
            g = smooth_branch_g(F, G, 5)
            check(f"forced g2=0 h={h} C2={C2v}", g[2], 0, results)
            check(f"forced g3=0 h={h} C2={C2v}", g[3], 0, results)
            vals[C2v] = g[5]
        d1, d2 = vals[1] - vals[0], vals[2] - vals[1]
        check(f"g5 affine in C2 h={h}", d2, d1, results)
        K5 = d1 * 128 * h ** 15 * q ** 7
        check(f"K5 h={h}", K5, 16 * h ** 5 * m * q ** 3 * H5_formula(C1, b, h, m, q), results)

    # Shared-band specialization m=b*h.
    for h, q, b, C1 in [(QQ(2), QQ(3), QQ(-2), QQ(1)), (QQ(-1), QQ(4), QQ(5), QQ(2))]:
        m = b * h
        check(f"shared-band H5 h={h}", H5_formula(C1, b, h, m, q), H5_shared(C1, b, h, q), results)

    print("ALL PASS" if all(results) else "SOME FAILED")
    assert all(results)


main()
