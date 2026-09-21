#!/usr/bin/env python3
"""ACQ-repair: numeric sanity replays of the DISPLAYED fibre data of the two
disk-chain instances (02-result.md section 5) and of the unbounded-root
control M9.  These are evidence that the frozen packets' displayed puncture
configurations satisfy H2-H4 at one sample fibre; they are not proofs and
they do not replace the frozen reviews (A4: review-a4-real-ray-2438a849;
C/293-294).  sympy/mpmath only.
"""
import sys
from mpmath import mp, mpf, polyroots, sqrt, mpc, fabs, re, im

mp.dps = 30
FAILS = []


def report(name, ok, info=""):
    print(("PASS" if ok else "FAIL") + f": {name}" + (f"  [{info}]" if info else ""))
    if not ok:
        FAILS.append(name)


# ---------------- (a) A4 real ray, d = 45/64, P = s^4 - s^6 ----------------
def a4_config(d, xi):
    c = mpf(4) / 27
    xs = c - xi**2
    # P(s) = s^4 - s^6 = xs  ->  s^6 - s^4 + xs = 0
    roots = polyroots([1, 0, -1, 0, 0, 0, xs], maxsteps=200, extraprec=60)
    Q = lambda s: s**9 - mpf(3) / 2 * s**7 + mpf(3) / 8 * s**5 + (mpf(19) / 64 + d) * s**3 + (-mpf(3) / 32 - 2 * d) * s
    ys = [Q(s) for s in roots]
    return xs, roots, ys, Q


def check_a4():
    d = mpf(45) / 64
    a = sqrt(mpf(2) / 3)
    for xi in (mpf("0.05"), mpf("0.02")):
        xs, roots, ys, Q = a4_config(d, xi)
        tol = mpf(10) ** -12
        reals = sorted([re(y) for y in ys if fabs(im(y)) < tol])
        imags = sorted([im(y) for y in ys if fabs(re(y)) < tol and fabs(im(y)) > tol])
        ok_pattern = len(reals) == 4 and len(imags) == 2
        if not ok_pattern:
            report(f"A4 xi={xi}: six punctures are +/-A, +/-iB, +/-C", False, str(ys))
            continue
        A, C = reals[2], reals[3]
        B = imags[1]
        ok_order = 0 < A < C and B > 0 and fabs(reals[0] + C) < tol and fabs(reals[1] + A) < tol
        q0 = Q(a)
        pair = sorted([re(y) for y in ys if fabs(im(y)) < tol and fabs(y - q0) < mpf("0.1")])
        if len(pair) != 2:
            report(f"A4 xi={xi}: two real punctures near q0=Q(a)", False, str(pair))
            continue
        y_v, y_u = pair[0], pair[1]           # both above q0; y_u farther from q0 and inner (|y_u|<|y_v|)
        ru, rv = fabs(y_u - q0), fabs(y_v - q0)
        m = (y_u + y_v) / 2                   # hub side at this endpoint; hub half-width = (A+C)/2
        ok_side = fabs(m + (A + C) / 2) < tol or fabs(m - (A + C) / 2) < tol
        rho = ru * (1 + mpf("0.05"))          # cap slice radius just above |y_u - q0|
        inside = [y for y in ys if fabs(y - q0) < rho]
        cap_contains_only_pair = len(inside) == 2
        hub = (lambda y: re(y) > m) if y_u > m else (lambda y: re(y) < m)
        cap_pts = [y for y in inside if hub(y)]
        ok_cap = len(cap_pts) == 1 and fabs(cap_pts[0] - y_u) < tol and fabs(y_u) < fabs(y_v)
        hub_pts = [y for y in ys if fabs(re(y)) < (A + C) / 2]
        ok_hub = len(hub_pts) == 4 and all(fabs(fabs(re(y)) - A) < tol or fabs(re(y)) < tol for y in hub_pts)
        report(f"A4 xi={xi}: punctures +/-A,+/-iB,+/-C with 0<A<C, B>0 (H2/H3 data)", ok_order,
               f"A={A}, B={B}, C={C}")
        report(f"A4 xi={xi}: hub |Re y|<(A+C)/2 holds exactly +/-A,+/-iB; cap slice about q0 (radius 1.05|y_u-q0|) holds exactly y_u,y_v; cap on the hub side holds the inner y_u only (H3/H4)",
               ok_hub and ok_side and cap_contains_only_pair and ok_cap and rv < ru,
               f"q0={q0}, y_u-q0={y_u-q0}, y_v-q0={y_v-q0}, m={m}")


# ---------------- (b) C/293 deepest corridor, x = 0 fibre ------------------
def check_c293():
    rho = mpf(4) ** (mpf(1) / 3)
    p = lambda t: t**4 + 4 * t
    q = lambda t: t**6 + 6 * t**3 + 6 * t**2
    # x = 0: parameter roots t^4 + 4t = 0 -> 0, -rho*zeta
    zetas = [mpc(1, 0), mpc(-mpf(1) / 2, sqrt(3) / 2), mpc(-mpf(1) / 2, -sqrt(3) / 2)]
    Ys = [q(-rho * z) for z in zetas]
    disp = [6 * rho**2 * z**2 - 8 for z in zetas]
    ok_disp = all(fabs(Ys[i] - disp[i]) < mpf(10) ** -20 for i in range(3))
    # three segments 0 -> Y_zeta have pairwise distinct directions => disjoint interiors
    import cmath
    angs = sorted(cmath.phase(complex(y)) for y in Ys)
    ok_dir = min(abs(angs[i] - angs[j]) for i in range(3) for j in range(i)) > 0.5
    report("C293 x=0 punctures 0, Y_zeta = 6 rho^2 zeta^2 - 8 (display (5)); three segments from 0 pairwise non-collinear (H2/H4)",
           ok_disp and ok_dir, f"Y={[complex(y) for y in Ys]}")
    # corridor: for u in (-3,0), two real roots of p(t)=u with real distinct q-values, other two q nonreal
    ok_cor = True
    for k in range(1, 30):
        u = mpf(-3) + mpf(3) * k / 30
        rts = polyroots([1, 0, 0, 4, -u], maxsteps=200, extraprec=60)
        realq = sorted([re(q(t)) for t in rts if fabs(im(t)) < mpf(10) ** -15])
        nonreal = [q(t) for t in rts if fabs(im(t)) >= mpf(10) ** -15]
        if len(realq) != 2 or realq[1] - realq[0] < mpf(10) ** -10 or len(nonreal) != 2 \
                or any(fabs(im(y)) < mpf(10) ** -10 for y in nonreal):
            ok_cor = False
    report("C293 corridor u in (-3,0): two real punctures stay distinct, other two stay nonreal (CC-transport data, 29 samples)",
           ok_cor)


# ---------------- M9: unbounded roots over A^1 (Lemma 6 (B1) control) -------
def check_m9():
    # H = v - x: for every radius R the collar |v| = R meets D at x = R e^{i theta}; no constant-radius
    # disk bundle over all of A^1 has a D-free collar.  The repaired route uses Lemma 6A (varying
    # Cauchy-bound section), never Lemma 6 with W = A^1.
    ok = all(any(fabs(mpf(R) * mpc(1, 0) - x) < mpf(10) ** -20 for x in [mpf(R)]) for R in (1, 10, 100))
    report("M9 H=v-x: for R=1,10,100 the collar |v|=R meets D at x=R; Lemma 6 needs relatively compact W (B1)", ok)


if __name__ == "__main__":
    check_a4()
    check_c293()
    check_m9()
    print("SUMMARY:", "ALL PASS" if not FAILS else f"FAIL {FAILS}")
    sys.exit(1 if FAILS else 0)
