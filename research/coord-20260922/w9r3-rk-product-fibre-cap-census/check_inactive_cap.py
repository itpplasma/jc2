#!/usr/bin/env python3
"""w9r3: inactive same-type cap multiplicity a_M = rs - 2*delta = r+s-1, and census.

Part A (exact, sympy): Bezout/resultant counts on two instances.
  (2,3): B = y^2-x^3 (kappa 1) and C = nodal cubic (y-q)^2 = 4 (x-p)^2 (x-p+1) (kappa 4).
  (3,4): C = generic immersed (t^3+a t, t^4+b t^2+c t) (kappa 1) and a neighbour of kappa 16.
  fibre framing = #(C n C'') for a distinct-kappa same-type C'' (= rs);
  disk framing  = 2*delta(C) (node count), cross-checked by translate count minus tangencies.
Part B (numerical oracle): Gauss linking integrals on S3_R of K_C with K_B, with the
  regular-fibre neighbour K_C'', and with the Hermitian-normal (disk-framed) push-off.
Part C: census of all cap patterns with u_C >= 1 inactive caps of multiplicity L0-1.
"""
import sys
from fractions import Fraction as Fr
from itertools import combinations_with_replacement as cwr
import numpy as np
import sympy as sp

OK = True


def check(name, cond, info=""):
    global OK
    OK = OK and bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (" : " + str(info) if info else ""))


t, t1, t2, x, y = sp.symbols("t t1 t2 x y")


def nroots_sqfree(poly):
    P = sp.Poly(sp.expand(poly), t)
    sqf = sp.gcd(P, P.diff(t)).degree() == 0
    return P.degree(), sqf


def node_pairs(X, Y):
    """number of ordered pairs t1 != t2 with equal image (= 2 delta if all nodes)."""
    P1 = sp.cancel((X.subs(t, t1) - X.subs(t, t2)) / (t1 - t2))
    P2 = sp.cancel((Y.subs(t, t1) - Y.subs(t, t2)) / (t1 - t2))
    R = sp.Poly(sp.resultant(P1, P2, t2), t1)
    # remove diagonal solutions t1=t2 (cusps would show up there): check none
    return R


def part_A():
    print("== Part A: exact counts")
    p, q = sp.Rational(3, 7), sp.Rational(2, 5)
    X = t**2 - 1 + p
    Y = 2 * t * (t**2 - 1) + q
    f2 = (y - q) ** 2 - 4 * (x - p) ** 2 * (x - p + 1)
    check("(2,3) param lies on implicit C", sp.expand(f2.subs({x: X, y: Y})) == 0)
    # lk(K_B, K_C): B = y^2 - x^3
    d, sq = nroots_sqfree((Y**2 - X**3))
    check("(2,3) #(B n C) = rs = 6, transverse", d == 6 and sq, (d, sq))
    check("(2,3) B-cusp and C-node not on B n C",
          sp.expand((Y**2 - X**3).subs(t, 1)) != 0 and sp.expand((Y**2 - X**3).subs(t, -1)) != 0)
    # fibre framing: neighbour of kappa 5, translated
    pp, qq = sp.Rational(-2, 9), sp.Rational(5, 11)
    f3 = (y - qq) ** 2 - 5 * (x - pp) ** 2 * (x - pp + 1)
    d, sq = nroots_sqfree(f3.subs({x: X, y: Y}))
    check("(2,3) fibre framing #(C n C'') = rs = 6", d == 6 and sq, (d, sq))
    # singular points of C: one node
    sol = sp.solve([f2, sp.diff(f2, x), sp.diff(f2, y)], [x, y], dict=True)
    H = sp.hessian(f2, (x, y))
    nodes = [s for s in sol if H.subs(s).det() != 0]
    check("(2,3) Sing C = one node (delta=1)", len(sol) == 1 and len(nodes) == 1, sol)
    R = node_pairs(X, Y)
    check("(2,3) ordered double-point pairs = 2 delta = 2", R.degree() == 2, R.as_expr())
    # translate route: #(C n (C+(eps,0))) - #{Y'=0}
    eps = sp.Rational(1, 100)
    d, sq = nroots_sqfree(f2.subs({x: X - eps, y: Y}))
    tang = sp.Poly(sp.diff(Y, t), t).degree()
    check("(2,3) translate route: 2delta = #(C n C_v) - #tangencies = 4-2", (d, sq, tang) == (4, True, 2),
          (d, sq, tang))
    print("   (2,3): a_M = rs - 2delta = 6 - 2 = 4 = r+s-1")

    a1, b2, b1 = sp.Rational(2, 3), sp.Rational(-5, 4), sp.Rational(1, 3)
    X = t**3 + a1 * t
    Y = t**4 + b2 * t**2 + b1 * t
    Xn = 2 * t**3 - t + sp.Rational(1, 2)
    Yn = t**4 + t**2 / 3 - 2 * t + sp.Rational(3, 5)
    Fn = sp.resultant(x - Xn, y - Yn, t)  # implicit neighbour, kappa = 1/16 * 16 ...
    d, sq = nroots_sqfree(Fn.subs({x: X, y: Y}))
    check("(3,4) fibre framing #(C n C'') = rs = 12", d == 12 and sq, (d, sq))
    cusp = sp.gcd(sp.Poly(sp.diff(X, t), t), sp.Poly(sp.diff(Y, t), t)).degree()
    R = node_pairs(X, Y)
    Rs = sp.gcd(R, R.diff(t1)).degree() == 0
    check("(3,4) immersed, 2delta = 6 ordered pairs, all distinct",
          cusp == 0 and R.degree() == 6 and Rs, (cusp, R.degree(), Rs))
    print("   (3,4): a_M = rs - 2delta = 12 - 6 = 6 = r+s-1")


# ---------------- Part B: numerical Gauss linking on S3_R ----------------
def trace(Xf, Yf, R, M=7000, lo=0.3, hi=60.0):
    th = np.linspace(0, 2 * np.pi, M, endpoint=False)
    a = np.full(M, lo)
    b = np.full(M, hi)
    for _ in range(80):
        m = 0.5 * (a + b)
        tt = m * np.exp(1j * th)
        g = np.abs(Xf(tt)) ** 2 + np.abs(Yf(tt)) ** 2 - R**2
        b = np.where(g > 0, m, b)
        a = np.where(g > 0, a, m)
    tt = 0.5 * (a + b) * np.exp(1j * th)
    return tt


def to_R4(xv, yv):
    return np.stack([xv.real, xv.imag, yv.real, yv.imag], axis=1)


def stereo(P, R, pole):
    u = P / R
    n = pole / np.linalg.norm(pole)
    Q, _ = np.linalg.qr(np.column_stack([n, np.eye(4)[:, :3]]))
    basis = Q[:, 1:4]
    s = u @ n
    return (u @ basis) / (1 - s)[:, None], s.max()


def gauss_lk(A, B):
    dA = np.roll(A, -1, 0) - A
    dB = np.roll(B, -1, 0) - B
    mA = A + 0.5 * dA
    mB = B + 0.5 * dB
    tot = 0.0
    for i in range(0, len(mA), 300):
        r = mA[i:i + 300, None, :] - mB[None, :, :]
        c = np.cross(dA[i:i + 300, None, :], dB[None, :, :])
        tot += np.sum(np.einsum("ijk,ijk->ij", c, r) / np.linalg.norm(r, axis=2) ** 3)
    return tot / (4 * np.pi)


def lk_on_sphere(curves, R, rng, tries=200):
    U = np.vstack(curves) / R
    best = None
    for _ in range(tries):
        n = rng.normal(size=4)
        n /= np.linalg.norm(n)
        m = (U @ n).max()
        if best is None or m < best[0]:
            best = (m, n)
    pts = [stereo(c, R, best[1]) for c in curves]
    return [p[0] for p in pts], best[0]


def disk_pushoff(Xf, Yf, dXf, dYf, tt, R, eps):
    xv, yv = Xf(tt), Yf(tt)
    nx, ny = -np.conj(dYf(tt)), np.conj(dXf(tt))
    nn = np.sqrt(np.abs(nx) ** 2 + np.abs(ny) ** 2)
    P = to_R4(xv + eps * nx / nn, yv + eps * ny / nn)
    return P * (R / np.linalg.norm(P, axis=1))[:, None]


def part_B():
    print("== Part B: numerical Gauss linking (independent oracle)")
    rng = np.random.default_rng(7)
    # (2,3) instance, same data as Part A
    p, q = 3 / 7, 2 / 5
    Xc = lambda s: s**2 - 1 + p
    Yc = lambda s: 2 * s * (s**2 - 1) + q
    dXc = lambda s: 2 * s
    dYc = lambda s: 6 * s**2 - 2
    Xb = lambda s: s**2
    Yb = lambda s: s**3
    pp, qq = -2 / 9, 5 / 11
    Xn = lambda s: s**2 - 1 + pp
    Yn = lambda s: np.sqrt(5.0) * s * (s**2 - 1) + qq
    R = 400.0
    tc = trace(Xc, Yc, R)
    KC = to_R4(Xc(tc), Yc(tc))
    KB = to_R4(*(lambda s: (Xb(s), Yb(s)))(trace(Xb, Yb, R)))
    KN = to_R4(*(lambda s: (Xn(s), Yn(s)))(trace(Xn, Yn, R)))
    KD = disk_pushoff(Xc, Yc, dXc, dYc, tc, R, 0.03 * R)
    sep = np.min(np.linalg.norm(KD - KC, axis=1)) / (0.03 * R)
    (C, Bc, N, D), smax = lk_on_sphere([KC, KB, KN, KD], R, rng)
    vals = [gauss_lk(C, Bc), gauss_lk(C, N), gauss_lk(C, D)]
    print("   (2,3) lk(K_C,K_B), lk(K_C,K_fib), lk(K_C,K_disk) =", [round(v, 4) for v in vals],
          "pole margin", round(1 - smax, 3), "push sep", round(sep, 3))
    iv = [round(abs(v)) for v in vals]
    same = np.sign(vals[0]) == np.sign(vals[1]) == np.sign(vals[2])
    check("(2,3) numeric |lk| = (6, 6, 2), common sign, near-integer",
          iv == [6, 6, 2] and same and max(abs(abs(v) - round(abs(v))) for v in vals) < 0.02)
    check("(2,3) numeric a_M = |lk_fib - lk_disk| = 4 = r+s-1", abs(round(vals[1] - vals[2])) == 4)
    # (3,4) instance
    a1, b2, b1 = 2 / 3, -5 / 4, 1 / 3
    Xc = lambda s: s**3 + a1 * s
    Yc = lambda s: s**4 + b2 * s**2 + b1 * s
    dXc = lambda s: 3 * s**2 + a1
    dYc = lambda s: 4 * s**3 + 2 * b2 * s + b1
    Xn = lambda s: 2 * s**3 - s + 0.5
    Yn = lambda s: s**4 + s**2 / 3 - 2 * s + 0.6
    R = 3000.0
    tc = trace(Xc, Yc, R)
    KC = to_R4(Xc(tc), Yc(tc))
    KN = to_R4(*(lambda s: (Xn(s), Yn(s)))(trace(Xn, Yn, R)))
    KD = disk_pushoff(Xc, Yc, dXc, dYc, tc, R, 0.03 * R)
    (C, N, D), smax = lk_on_sphere([KC, KN, KD], R, rng)
    vals = [gauss_lk(C, N), gauss_lk(C, D)]
    print("   (3,4) lk(K_C,K_fib), lk(K_C,K_disk) =", [round(v, 4) for v in vals],
          "pole margin", round(1 - smax, 3))
    check("(3,4) numeric |lk| = (12, 6), a_M = 6 = r+s-1",
          [round(abs(v)) for v in vals] == [12, 6] and abs(round(vals[0] - vals[1])) == 6
          and max(abs(abs(v) - round(abs(v))) for v in vals) < 0.02)


# ---------------- Part C: census with inactive caps ----------------
def part_C():
    print("== Part C: census, B-caps a_j=(L0-1)/e_j, inactive caps a_M=L0-1 (e_M:=1, c_M=0)")
    from math import gcd
    stats = {"patterns": 0, "fail_4.2": 0, "fail_4.4": 0, "fail_int": 0, "annulus": 0,
             "axis_sphere": 0, "survive": 0}
    surv44 = set()
    for s in range(3, 10):
        for r in range(2, s):
            if gcd(r, s) != 1:
                continue
            L0 = r + s
            A = L0 - 1
            divs = [d for d in range(1, A + 1) if A % d == 0]
            for hM in range(1, 5):
                for uC in range(1, 4):
                    for tt in range(0, 3):
                        for cones in cwr(range(2, 14), tt):
                            for aB in cwr(divs, hM):
                                stats["patterns"] += 1
                                caps = [(a, A // a) for a in aB] + [(A, 1)] * uC  # (a, e)
                                if tt + sum(1 for a, _ in caps if a > 1) > 2:
                                    stats["fail_4.2"] += 1
                                    continue
                                N = hM + uC
                                Pi = 1
                                for c in cones:
                                    Pi *= c
                                for a, _ in caps:
                                    Pi *= a
                                rhs = Pi * (N - 2 + tt - sum(Fr(1, c) for c in cones)
                                            + sum(Fr(1, a) for a, _ in caps))
                                if rhs != L0:
                                    stats["fail_4.4"] += 1
                                    continue
                                surv44.add((r, s, hM, uC, cones, aB))
                                Q = [Fr(1) * (1 - Fr(Pi, a)) / a for a, _ in caps]
                                if any(q.denominator != 1 for q in Q):
                                    stats["fail_int"] += 1
                                    continue
                                reg = [i for i, (a, _) in enumerate(caps) if a == 1]
                                if len(reg) >= 2:
                                    i, j = reg[:2]
                                    S2 = Q[i] + Q[j] + 2 * Pi  # Q_ij = -Pi
                                    c = caps[j][1] - caps[i][1]
                                    if S2 + abs(c) > -2:
                                        stats["annulus"] += 1
                                        continue
                                exc = [i for i, (a, _) in enumerate(caps) if a > 1]
                                # exceptional fibres of a Seifert fibration of S3 are unknots:
                                # capped disk = embedded sphere, square Q_ii, <c1,.> = 1-e_i
                                if any(Q[i] + abs(1 - caps[i][1]) > -2 for i in exc):
                                    stats["axis_sphere"] += 1
                                    continue
                                stats["survive"] += 1
                                print("   SURVIVOR", r, s, hM, uC, cones, aB)
    print("   ", stats)
    print("    (4.4') survivors:", sorted(surv44)[:12], "... total", len(surv44))
    only = all(hM == 1 and uC == 1 and cones == () and aB == (1,) for (_, _, hM, uC, cones, aB) in surv44)
    check("(4.4') survivors are exactly hM=1,u_C=1,t=0,a_B=1 (one per (r,s))", only and len(surv44) > 0)
    check("census: no pattern survives (4.2'),(4.4'),(H.3),(S), axis sphere", stats["survive"] == 0)


if __name__ == "__main__":
    part_A()
    part_B()
    part_C()
    print("ALL PASS" if OK else "SOME FAIL")
    sys.exit(0 if OK else 1)
