#!/usr/bin/env sage
"""Cross-model independent review script (Sonnet) for R29_Q3_TRIPLE_TWO_ONE_PARTIAL.

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

Independent re-derivation of the note-19 / checker
`check_triple_root_3_2_1_double_root_partial.py` claims, by a different
method: an exact rational Newton-Puiseux engine built from scratch with
SageMath multivariate polynomial rings (no sympy, no reuse of the checker's
convolution/compose functions), evaluated at concrete random exact
rational instances rather than fully symbolically. This is run with
`sage review_20260919_sonnet_triple_two_one_partial.py`.

For each claimed local coefficient identity the script builds the actual
global sextic A0(u)=(u-a)^3(u-c)^2(u-d) with a=c-h, c, d=c+q at concrete
rational h,q,c, reconstructs the packet-13 C0(u)/D0(u)/E0(u) polynomials
from a chosen local jet (C0,C1,C2 at u=c) exactly as packet-13 prescribes,
builds Psi=A0+sB0+s^2C0+s^3D0+s^4E0, F=Psi_t, G=4Psi-sPsi_s, solves the
smooth critical branch t(s) order by order via the implicit function
recursion t_n = -[coeff_{s^n} F(T_{n-1},s)]/F_tt(0,0), and reads off
g_n = coeff_{s^n} G(s,t(s)).  It also cross-checks the double-zero,
C1=0 exceptional branch against Singular's local standard-basis `vdim`,
which computes dim_C C[[s,v]]/(F,G) directly (no smooth-branch assumption
at all) -- an independent confirmation of I_c by a wholly different
algorithm.
"""

Rb = PolynomialRing(QQ, ['t', 's'])
t, s = Rb.gens()


def build_FG(h, q, c, m, b, C0loc, C1loc, C2loc, d0):
    """a=c-h (triple), c (double), d=c+q (simple); B=m*t+b*t^2 (local jet
    of the global quadratic band at c); C jet (C0loc,C1loc,C2loc) rebuilt
    into the packet-13 global C0(u); D0=d0-b*u; E0 the packet-13 formula."""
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
    return F, G, a, d, A0


def smooth_branch_g(F, G, order):
    Ft0 = F.derivative(t)(t=0, s=0)
    assert Ft0 != 0, "F_tt(0,0) must be nonzero (the note's F_t(0,0))"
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


def main():
    results = []

    # B identically zero: g2=2*C0, g3=d0=lambda.
    for h, q, c, C0loc, d0 in [(QQ(2), QQ(3), QQ(5), QQ(7) / 3, QQ(11) / 2),
                                (QQ(-3), QQ(5), QQ(1) / 2, QQ(-2), QQ(9) / 4)]:
        F, G, a, d, A0 = build_FG(h, q, c, QQ(0), QQ(0), C0loc, QQ(2), QQ(-1), d0)
        g = smooth_branch_g(F, G, 4)
        check(f"B=0 g2 h={h}", g[2], 2 * C0loc, results)
        check(f"B=0 g3 h={h}", g[3], d0, results)

    # Simple zero of the band at the double root: g2 independent of b.
    for h, q, c, m, b, C0loc in [(QQ(2), QQ(3), QQ(5), QQ(7) / 2, QQ(0), QQ(1) / 3),
                                  (QQ(2), QQ(3), QQ(5), QQ(7) / 2, QQ(9), QQ(1) / 3),
                                  (QQ(-1), QQ(4), QQ(2), QQ(3), QQ(-5), QQ(2))]:
        F, G, a, d, A0 = build_FG(h, q, c, m, b, C0loc, QQ(0), QQ(0), QQ(1))
        g = smooth_branch_g(F, G, 3)
        check(f"simple-zero g2 h={h},b={b}", g[2],
              (4 * C0loc * h ** 3 * q + m ** 2) / (2 * h ** 3 * q), results)

    # Double zero of the band at the double root.
    for h, q, c, b, C0loc, d0 in [(QQ(2), QQ(3), QQ(5), QQ(4), QQ(6), QQ(1)),
                                   (QQ(-1), QQ(4), QQ(2), QQ(-3), QQ(2), QQ(-5))]:
        F, G, a, d, A0 = build_FG(h, q, c, QQ(0), b, C0loc, QQ(0), QQ(0), d0)
        g = smooth_branch_g(F, G, 4)
        check(f"double-zero g2 h={h}", g[2], 2 * C0loc, results)
        check(f"double-zero g3 h={h}", g[3], d0 - b * c, results)
        check(f"double-zero g4 h={h}", g[4], 0, results)

    # Forced locus C0=0, d0=b*c: g5 pivot formula, generic C1.
    for h, q, c, b, C1v in [(QQ(2), QQ(3), QQ(5), QQ(4), QQ(7)),
                             (QQ(-1), QQ(4), QQ(2), QQ(-3), QQ(2))]:
        d0 = b * c
        F, G, a, d, A0 = build_FG(h, q, c, QQ(0), b, QQ(0), C1v, QQ(0), d0)
        g = smooth_branch_g(F, G, 6)
        check(f"forced g5 h={h}", g[5], C1v * b * (-C1v + 2 * h ** 3 * q) / (4 * h ** 6 * q ** 2), results)

    # Exceptional C1=0 sub-branch: g6 != 0.
    h, q, c, b = QQ(2), QQ(3), QQ(5), QQ(4)
    d0 = b * c
    F, G, a, d, A0 = build_FG(h, q, c, QQ(0), b, QQ(0), QQ(0), QQ(0), d0)
    g = smooth_branch_g(F, G, 6)
    check("forced g6 (C1=0)", g[6], -b ** 2 / (2 * h ** 3 * q), results)

    # Remaining simple root d is a unit: F(0,d)=A0'(d)=(h+q)^3 q^2.
    Ru = PolynomialRing(QQ, 'u')
    u = Ru.gen()
    h, q, c = QQ(2), QQ(3), QQ(5)
    a, d = c - h, c + q
    A0 = Ru((u - a) ** 3 * (u - c) ** 2 * (u - d))
    check("A0'(d) unit", A0.derivative()(d), (h + q) ** 3 * q ** 2, results)

    # Independent Singular local-ring-dimension cross-check of I_c=6 on the
    # forced double-zero, C1=0 chart -- a wholly different algorithm from the
    # smooth-branch series above (no assumption that F is a smooth pencil).
    import subprocess
    import tempfile
    from pathlib import Path

    def singular_vdim(Fpoly, Gpoly):
        Fs = str(Fpoly).replace("**", "^").replace("t", "v")
        Gs = str(Gpoly).replace("**", "^").replace("t", "v")
        script = (f"ring r=0,(s,v),ds;\npoly F = {Fs};\npoly G = {Gs};\n"
                   f"ideal I = F,G;\nideal J = std(I);\nint d = vdim(J);\nd;\nquit;\n")
        with tempfile.NamedTemporaryFile("w", suffix=".sing", delete=False) as fh:
            fh.write(script)
            path = fh.name
        out = subprocess.run(["Singular", "-q", path], capture_output=True, text=True, timeout=120)
        Path(path).unlink(missing_ok=True)
        for line in reversed(out.stdout.strip().splitlines()):
            line = line.strip()
            if line.lstrip("-").isdigit():
                return int(line)
        raise RuntimeError(out.stdout + out.stderr)

    h, q, c, b = QQ(2), QQ(3), QQ(5), QQ(4)
    d0 = b * c
    F, G, a, d, A0 = build_FG(h, q, c, QQ(0), b, QQ(0), QQ(0), QQ(0), d0)
    dim = singular_vdim(F, G)
    check("Singular local vdim I_c = 6 (double-zero, C1=0)", dim, 6, results)

    print("ALL PASS" if all(results) else "SOME FAILED")
    assert all(results)


main()
