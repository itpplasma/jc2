#!/usr/bin/env python3
"""Reviewer oracle for Theorem T (SI-stein-trace), independent of the
candidate's Gauss-integral script.

(1) lk(K_cap, K'_cap) and w(beta_M) by SIGNED CROSSING COUNTING in the
    annulus projection (theta = arg x, Re y) with height Im y of the solid
    torus {|x| = R} x D_y on the polydisc face.  The global crossing sign is
    calibrated ONCE by the textbook case q = 1, beta = 0: then Y = Tot(O(-N_c))
    over P^1, Sigma is the zero section, Sigma^2 = -N_c (for N_c = 1, the
    exceptional curve of a blow-up).  Nothing from the candidate's script is
    imported.
(2) The candidate's seven cases, plus reviewer mutations:
    (2,5,w^4)   same (q,e) = (2,3) as (2,5,w^2) but a different beta:
                predicted n = -6 (not -8), K_cap = unknot;
    (3,5,w+w^2) same (q,e) as (3,5,w): predicted n = -13;
    (1,4,0)     the non-torsor O(-4) control: predicted n = -4 = Z^2.
(3) The coprime dictionary (Theorem S numbers) and the sign of the identity.
(4) A numeric check of the (4,10) Puiseux-at-infinity expansion of Section 1.
"""
import sys
import numpy as np


def Yfun(q, Nc, beta, c, t):
    y = c * t ** (-Nc)
    for k, b in beta.items():
        y = y - b * t ** (k - Nc)
    return y


def crossings(q, Nc, beta, cK, cKp, rho=1.8, N=200000):
    """Return (sum of mixed crossing signs, sum of self crossing signs of K).
    The closed curve K is parametrised by phi in [0, 2 pi q): t = rho e^{i phi/q},
    x = t^q; points over the same x differ by phi -> phi + 2 pi m."""
    M = N * q
    phi = np.linspace(0.0, 2 * np.pi * q, M, endpoint=False)
    dphi = phi[1] - phi[0]
    K = Yfun(q, Nc, beta, cK, rho * np.exp(1j * phi / q))
    Kp = Yfun(q, Nc, beta, cKp, rho * np.exp(1j * phi / q))

    def count(A, B):
        d = A - B
        re = d.real
        s = np.sign(re)
        idx = np.where(s * np.roll(s, -1) < 0)[0]
        total = 0
        for i in idx:
            j = (i + 1) % M
            lam = re[i] / (re[i] - re[j])
            im = d.imag[i] + lam * (d.imag[j] - d.imag[i])
            dA = (A[j].real - A[i].real) / dphi
            dB = (B[j].real - B[i].real) / dphi
            if im > 0:
                sgn = np.sign(dB - dA)
            else:
                sgn = np.sign(dA - dB)
            total += sgn
        return total

    mixed = 0
    for m in range(q):
        mixed += count(K, np.roll(Kp, -m * N))
    selfc = 0
    for m in range(1, q):
        selfc += count(K, np.roll(K, -m * N))
    return mixed, selfc / 2.0


def predicted(q, Nc, beta):
    zeta = np.exp(2j * np.pi / q)
    w = 0
    for d in range(1, q):
        exps = sorted({k - Nc for k in beta}, reverse=True)
        top = None
        for j in exps:
            if abs(beta[j + Nc] * (1 - zeta ** (d * j))) > 1e-12:
                top = j
                break
        if top is None:
            return None, None
        w += top
    return -Nc + w, w


CASES = [
    # q, Nc, beta, expected n, knot label
    (1, 1, {}, -1, "O(-1) calibration: Z^2 = -1 (exceptional curve)"),
    (1, 4, {}, -4, "O(-4) control (beta = 0, not a torsor): Z^2 = -4"),
    (1, 6, {3: 1.0}, -6, "Y_3 torsor (candidate case)"),
    (2, 3, {2: 1.0}, -4, "D_2 chart (candidate)"),
    (3, 4, {3: 1.0}, -6, "D_3 chart (candidate)"),
    (2, 5, {2: 1.0}, -8, "(2,5,w^2) K=T(2,-3) (candidate)"),
    (3, 4, {2: 1.0}, -8, "(3,4,w^2) K=T(3,-2) (candidate)"),
    (3, 5, {1: 1.0}, -13, "(3,5,w) K=T(3,-4) (candidate)"),
    (2, 3, {1: 1.0, 4: 1.0}, -2, "(2,3,w+w^4) reviewer witness (candidate)"),
    (2, 5, {4: 1.0}, -6, "MUTATION (2,5,w^4): same (q,e)=(2,3), K=unknot"),
    (3, 5, {1: 1.0, 2: 1.0}, -13, "MUTATION (3,5,w+w^2): same (q,e)=(3,2)"),
    (2, 5, {2: 1.0, 3: 1.0}, -8, "MUTATION (2,5,w^2+w^3): same (q,e)=(2,3)"),
]


def part1():
    print("== 1. crossing-count oracle (calibrated by O(-1)) ==")
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 100003   # odd: avoid sample points landing on crossings
    cal_mixed, _ = crossings(1, 1, {}, 0.0, 1.0, N=N)
    sgn = -1.0 / (cal_mixed / 2.0)   # force lk(O(-1)) = -1
    print(f"   calibration: raw half-crossing-sum for O(-1) = {cal_mixed/2:+.0f}; global sign factor = {sgn:+.0f}")
    ok = True
    for q, Nc, beta, n_exp, label in CASES:
        n_pred, w_pred = predicted(q, Nc, beta)
        mixed, selfc = crossings(q, Nc, beta, 0.0, 1.0, N=N)
        lk = sgn * mixed / 2.0
        wr = sgn * selfc
        good = (abs(lk - n_exp) < 1e-9) and (n_pred == n_exp) and (abs(wr - w_pred) < 1e-9)
        ok &= good
        e = Nc - q
        sl = w_pred - q
        print(f"   {label}: q={q} Nc={Nc} beta={beta}  lk={lk:+.0f} writhe={wr:+.0f}  "
              f"pred n={n_pred} w={w_pred}  expected n={n_exp}  e={e} |c1|={max(e-1,0)} "
              f"n+|c1|={n_pred + abs(Nc-q-1)} sl-1={sl-1}  {'PASS' if good else 'FAIL'}")
    print("   ALL PASS" if ok else "   SOME FAIL")
    return ok


def part3():
    print("== 3. coprime dictionary (Theorem S (0.1) numbers vs (T2)) ==")
    from math import gcd
    ok = True
    for A in range(2, 9):
        for B in range(A + 1, 13):
            if gcd(A, B) != 1:
                continue
            g = (A - 1) * (B - 1) // 2
            n, e = 1 - A * B, 2 * A * B - A - B - 1
            lhs = n + (e - 1)
            sl = lhs + 1
            ok &= (lhs == 2 * g - 2) and (sl == 2 * g - 1)
            # Theorem S: lhs <= 2 tau(T(A,-B)) = -2g must FAIL; (T3): lhs <= 2 tau - 2 must FAIL
            ok &= not (lhs <= -2 * g) and not (lhs <= -2 * g - 2)
            # classical Bennequin for K = T(A,-B): sl <= 2 g(K) - 1 = 2g - 1: EQUALITY (not violated)
            ok &= (sl <= 2 * g - 1)
            # Plamenevskaya for T(A,-B): sl <= -2g - 1: violated
            ok &= not (sl <= -2 * g - 1)
    print(f"   2<=A<B<=12 coprime: n+|c1| = 2g-2, sl = 2g-1; classical Bennequin holds with equality,"
          f" Plamenevskaya/MPV violated: {'PASS' if ok else 'FAIL'}")
    # general-Y scope: identity needs Nc >= q+1
    q, Nc = 3, 2
    print(f"   scope check: (q,Nc)=({q},{Nc}) has Nc-q-1 = {Nc-q-1} < 0: n+|c1| = w - Nc + |Nc-q-1| = w - q - 1 + {2*max(0,q+1-Nc)}; "
          f"(T2) as written needs N_c >= q+1 (automatic for Keller: e >= 1)")
    return ok


def part4():
    """Exact Puiseux expansion at infinity: z^n1 = p(t), t = u/sigma, sigma = 1/z,
    u = (1 + lower(p)(t)/t^n1)^(-1/n1) solved by a convergent fixed point in sigma."""
    print("== 4. exact Puiseux-at-infinity check of Section 1 / script A ==")
    import sympy as sp
    from math import gcd
    t, sg = sp.symbols('t sigma')
    cases = {
        "lam=3 (4,10) member": (t**4 + 4*t, t**10 + 10*t**7 + 3*t**6 + 30*t**4 + 18*t**3 - 2*t**2 + 20*t,
                                [10, -1], {-8: sp.Rational(-385, 8)}),
        "C/280 (4,6) a=1": (t**4 + t, t**6 + sp.Rational(3, 2)*t**3, [6, -3], {-12: sp.Rational(-231, 32768)}),
    }
    ok = True
    for name, (p, q, chars_expected, cand_suspect) in cases.items():
        n1 = sp.degree(p, t); ORD = 30
        low = sp.expand(p - t**n1)
        u = sp.Integer(1)
        for _ in range(12):
            u = sp.expand(sp.series((1 + low.subs(t, u/sg) * sg**n1 / u**n1)**sp.Rational(-1, n1), sg, 0, ORD).removeO())
        chk = sp.expand(sp.series(p.subs(t, u/sg) * sg**n1, sg, 0, ORD - n1).removeO())
        Q = sp.expand(sp.series(q.subs(t, u/sg), sg, 0, 14).removeO())
        terms = [(-k, Q.coeff(sg, k)) for k in range(-12, 14) if Q.coeff(sg, k) != 0]
        g = n1; chars = []
        for e, c in terms:
            if e % g != 0:
                chars.append(e); g = gcd(g, abs(e))
            if g == 1:
                break
        good = (chk == 1) and (chars == chars_expected)
        ok &= good
        print(f"   {name}: p(t)*sigma^n1 == 1: {chk == 1}; nonzero exponents down to -12: {[(e, str(c)) for e, c in terms]}")
        print(f"      characteristic exponents {chars} (candidate: {chars_expected})  {'PASS' if good else 'FAIL'}")
        for e, c in cand_suspect.items():
            mine = Q.coeff(sg, -e)
            print(f"      candidate script prints c_{e} = {c}; exact value = {mine}  -> {'AGREES' if mine == c else 'DISAGREES (truncation artifact in chart_trace_identity.py; not load-bearing)'}")
    return ok


if __name__ == "__main__":
    r1 = part1()
    r3 = part3()
    r4 = part4()
    print("OVERALL:", "PASS" if (r1 and r3 and r4) else "FAIL")
