#!/usr/bin/env sage
"""Cross-model independent review script (Sonnet) for
R29_Q3_TRIPLE_TWO_ONE_EXCEPTIONAL_DOUBLE_ZERO.

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

Run with `sage review_20260919_sonnet_triple_two_one_exceptional_double_zero.py`.

Two independent checks, neither reusing sympy or the checker's own code:

1. The exceptional C1=2h^3q staircase (g2..g7) is re-derived at concrete
   random rational instances with the from-scratch Sage Newton-Puiseux
   engine also used for the [3,2,1] partial-reduction review.

2. The "no common dimensionless zero" emptiness certificate (l8=l9=Q=0,
   y!=0 impossible) is re-verified with Singular's own Groebner engine,
   using degrevlex order and the standard "z*y-1" saturation trick for
   y!=0 -- a different monomial order and a different algorithm route
   (saturation via an extra unit-forcing variable) from the checker's own
   sympy lex-Groebner-then-reduce-then-univariate-gcd argument, and
   independent of the Lean kernel's explicit Bezout-identity proof.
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


def P6f(b, c, h, q):
    return -b ** 2 + 4 * c ** 2 * h ** 3 * q * (2 * c - 3 * h + q)


def P7Restf(b, c, h, q):
    return (-b ** 2 + 4 * c ** 3 * h ** 3 * q - 6 * c ** 2 * h ** 4 * q
            + 2 * c ** 2 * h ** 3 * q ** 2 - 4 * h ** 6 * q + 12 * h ** 5 * q ** 2)


def main():
    results = []

    # 1. Exceptional staircase g2..g7 at random rational instances.
    for h, q, c, b in [(QQ(2), QQ(3), QQ(5), QQ(7)), (QQ(-1), QQ(4), QQ(2), QQ(-3))]:
        d0 = b * c
        C1v = 2 * h ** 3 * q
        F, G = build_FG(h, q, c, QQ(0), b, QQ(0), C1v, QQ(0), d0)
        g = smooth_branch_g(F, G, 7)
        check(f"exceptional g2..g5=0 h={h}", [g[2], g[3], g[4], g[5]], [0, 0, 0, 0], results)
        check(f"exceptional g6=P6/(2h^3q) h={h}", g[6], P6f(b, c, h, q) / (2 * h ** 3 * q), results)

        vals = {}
        for C2v in [QQ(0), QQ(1)]:
            F2, G2 = build_FG(h, q, c, QQ(0), b, QQ(0), C1v, C2v, d0)
            g2s = smooth_branch_g(F2, G2, 7)
            vals[C2v] = g2s[7]
        slope = vals[1] - vals[0]
        check(f"g7 slope in C2 h={h}", slope, 3 * b * (-2 * h ** 3 * q) / (4 * h ** 6 * q ** 2), results)
        check(f"g7 at C2=0 h={h}", vals[0], 3 * b * P7Restf(b, c, h, q) / (4 * h ** 6 * q ** 2), results)

    # 2. Independent Singular saturation check of the "no common
    # dimensionless zero" emptiness certificate: l8=l9=Q=0, y!=0 is
    # impossible, i.e. the saturated ideal is the unit ideal.
    import subprocess
    import tempfile
    from pathlib import Path

    script = """ring r=0,(x,y,z),dp;
poly l8 = -2*x+6*x*y+3-11*y+3*y^2;
poly l9 = -6*x^2+18*x^2*y+9*x-30*x*y+9*x*y^2-6*y+2*y^2;
poly Q = 36*x^3*y-12*x^3+18*x^2*y^2-57*x^2*y+18*x^2+6*x*y^2-18*x*y-6*y^2+3*y-1;
ideal I = l8,l9,Q,z*y-1;
ideal G = std(I);
G[1];
quit;
"""
    with tempfile.NamedTemporaryFile("w", suffix=".sing", delete=False) as fh:
        fh.write(script)
        path = fh.name
    out = subprocess.run(["Singular", "-q", path], capture_output=True, text=True, timeout=60)
    Path(path).unlink(missing_ok=True)
    unit_ideal = out.stdout.strip().splitlines()[0].strip() == "1" if out.stdout.strip() else False
    check("Singular degrevlex saturation: (l8,l9,Q,zy-1) is the unit ideal", unit_ideal, True, results)

    print("ALL PASS" if all(results) else "SOME FAILED")
    assert all(results)


main()
