#!/usr/bin/env python3
"""Exact self-audit for the corrected beta=9,s=7 R3 reduction.

This checks polynomial-division identities and triangular dependence. It does
NOT certify existence of a tail solution or replace the written proof.
"""
import json
import random
import sympy as sp


t = sp.symbols("t")
checks = 0


def check(cond, label):
    global checks
    if not cond:
        raise AssertionError(label)
    checks += 1


# ---------------------------------------------------------------------------
# 1. Universal triangularity of [L R3 / D]_+ at deg D=9, deg L=7.
# ---------------------------------------------------------------------------
d = sp.symbols("d0:9")
l = sp.symbols("l0:8")
r = sp.symbols("r0:9")
D = t**9 + sum(d[i] * t**i for i in range(9))
L = sum(l[i] * t**i for i in range(8))
R = sum(r[i] * t**i for i in range(9))
T, Rem = sp.div(sp.Poly(L * R, t), sp.Poly(D, t))
T = sp.expand(T.as_expr())

for k in range(7):
    qk = sp.Poly(T, t).coeff_monomial(t**k)
    for j in range(k + 2):
        check(sp.diff(qk, r[j]) == 0,
              f"q_{k} independent of r_{j}")

check(sp.expand(sp.Poly(T, t).coeff_monomial(t**6) - l[7] * r[8]) == 0,
      "q6=l7*r8")


# ---------------------------------------------------------------------------
# 2. Explicit top coefficient of the actual third quotient-chain remainder.
# ---------------------------------------------------------------------------
ell, l6, l5, d8, d7 = sp.symbols("ell l6 l5 d8 d7")
Dtop = t**9 + d8 * t**8 + d7 * t**7
Ltop = ell * t**7 + l6 * t**6 + l5 * t**5
c0 = sp.Rational(3, 8)


def qr(expr, divisor):
    q, rr = sp.div(sp.Poly(sp.expand(expr), t), sp.Poly(divisor, t))
    return sp.expand(q.as_expr()), sp.expand(rr.as_expr())


Pi, _ = qr(c0 * Ltop**2, Dtop)
N, _ = qr(Ltop * Pi, Dtop)
Q, R3 = qr(Ltop * N, Dtop)
r8_actual = sp.Poly(R3, t).coeff_monomial(t**8)
r8_expected = c0 * ell**2 * (
    6 * l6**2 - 12 * l6 * d8 * ell + 4 * l5 * ell
    + 6 * d8**2 * ell**2 - 3 * d7 * ell**2
)
check(sp.expand(r8_actual - r8_expected) == 0, "explicit r8 formula")
check(sp.expand(sp.Poly(Q, t).coeff_monomial(t) - c0 * ell**4) == 0,
      "lc(Q)=3/8 ell^4")


# ---------------------------------------------------------------------------
# 3. Finite exact checks of the affine E6 = (9B/8)R3-gamma*T3+G identity
#    and the GENERAL degree-8/7 reductions.  The paper theorem subsequently
#    applies the valid first-five consequence deg R2<=7 to the degree-8 line.
# ---------------------------------------------------------------------------
rng = random.Random(20260911)
for case in range(8):
    Dc = t**9 + sum(sp.Integer(rng.randint(-2, 2)) * t**i for i in range(9))
    lcL = sp.Integer(rng.choice([-2, -1, 1, 2]))
    Lc = lcL * t**7 + sum(sp.Integer(rng.randint(-2, 2)) * t**i
                           for i in range(7))

    def qrc(expr):
        q, rr = sp.div(sp.Poly(sp.expand(expr), t), sp.Poly(Dc, t))
        return sp.expand(q.as_expr()), sp.expand(rr.as_expr())

    Pic, R1c = qrc(c0 * Lc**2)
    Nc, R2c = qrc(Lc * Pic)
    Qc, R3c = qrc(Lc * Nc)

    A = sp.Rational(rng.randint(-3, 3) or 1, rng.randint(1, 3))
    B = sp.Rational(rng.randint(-3, 3) or 1, rng.randint(1, 3))
    C = sp.Rational(rng.randint(-3, 3) or 1, rng.randint(1, 3))
    D0 = sp.Rational(rng.randint(-3, 3), rng.randint(1, 3))
    a8 = sp.Rational(rng.randint(-3, 3), rng.randint(1, 3))
    a5 = sp.Rational(rng.randint(-3, 3), rng.randint(1, 3))
    a4 = sp.Rational(rng.randint(-3, 3), rng.randint(1, 3))
    a3 = sp.Rational(rng.randint(-3, 3), rng.randint(1, 3))
    am1 = sp.Rational(rng.randint(-3, 3), rng.randint(1, 3))
    am2 = sp.Rational(rng.randint(-3, 3), rng.randint(1, 3))

    alpha = 2 * A + sp.Rational(16, 27) * a8
    beta1 = sp.Rational(3, 4) * B
    gamma = sp.Rational(3, 4) * C
    Ec = sp.expand(A * Lc + B * Pic + C * Nc + D0)
    Hc = sp.expand(alpha * Pic + beta1 * Nc + gamma * Qc)

    J0 = sp.expand(-alpha * R1c - beta1 * R2c
                   - sp.Rational(2, 3) * a4 * Ec
                   - (sp.Rational(3, 4) * D0 + sp.Rational(1, 2) * a3) * Lc
                   - am2)
    Jc = sp.expand(J0 - gamma * R3c)
    T3c, _ = qrc(Lc * R3c)
    X10, _ = qrc(Lc * J0)
    X1, _ = qrc(Lc * Jc)
    Y1, _ = qrc(Ec * Hc)

    R7c = -(
        5 * a5 * Ec**2 + 8 * a4 * Ec * Lc + 3 * a3 * Lc**2
        + 24 * am1 * Ec + 24 * am2 * Lc
    ) / 216
    Z7, _ = qrc(R7c)

    oN = -A / 6 - sp.Rational(8, 243) * a8
    oQ = -B / 16
    Omegac = sp.expand(oN * Nc + oQ * Qc)

    E6 = sp.expand(18 * Omegac * Dc + Lc * Hc + Ec * Pic
                   + X1 + Y1 - 18 * Z7)
    G = sp.expand(18 * oN * Dc * Nc + 18 * oQ * Lc * Nc
                  + Lc * Hc + Ec * Pic + X10 + Y1 - 18 * Z7)
    rhs = sp.expand(sp.Rational(9, 8) * B * R3c - gamma * T3c + G)
    check(sp.expand(E6 - rhs) == 0, f"affine R3 identity case {case}")

    P6 = sp.Poly(E6, t)
    r3p = sp.Poly(R3c, t)
    lqp = sp.Poly(Lc * Qc, t)
    r2p = sp.Poly(R2c, t)

    # General identities before imposing the first-five consequence
    # deg(R2)<=7.  Under that hypothesis the R2 t^8 term vanishes and the
    # paper's degree-eight equation follows.
    check(sp.expand(
        P6.coeff_monomial(t**8)
        - ((3 * A + sp.Rational(16, 27) * a8)
           * r2p.coeff_monomial(t**8)
           + sp.Rational(9, 8) * B * r3p.coeff_monomial(t**8)
           + sp.Rational(9, 8) * C * lqp.coeff_monomial(t**8))) == 0,
        f"general degree8 reduction case {case}")
    check(sp.expand(
        P6.coeff_monomial(t**7)
        - ((3 * A + sp.Rational(16, 27) * a8)
           * r2p.coeff_monomial(t**7)
           + sp.Rational(9, 8) * B * r3p.coeff_monomial(t**7)
           + sp.Rational(9, 8) * C * lqp.coeff_monomial(t**7))) == 0,
        f"general degree7 reduction case {case}")

print(json.dumps({
    "status": "PASS",
    "checks": checks,
    "scope": (
        "exact triangular polynomial division, symbolic top-coefficient formula, "
        "and finite exact replay of corrected E6/R3 identities; first-five "
        "degree hypotheses remain written-proof inputs, not random-sample assumptions"
    )
}, sort_keys=True, indent=2))
