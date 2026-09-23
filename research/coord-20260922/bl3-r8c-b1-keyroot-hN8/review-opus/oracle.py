#!/usr/bin/env python3
"""Reviewer oracle (fresh, no code shared with check_hn8/oracle_hn8/check_e3).
Run: timeout 120 python3 oracle.py
 A  data from NQ closed forms p3=2+2z1+z2, pN=6+7z1+4z2+z3 (z=2m), q likewise (z'=3m)
 B  brute-force windows over a monomial box (no closed form)
 C  m-support = weight -h monomials whose square satisfies the E3 bound; proper-power test by exponent gcd
 D  L0 degrees by brute force (u^d admissible for P / Q), immersion filter incl. P0==0 or Q0==0,
    exclusion by N-L0* (non-pp) or by the proper-power value set (pp), then E3 test at h=14
 E  exact kernel of s -> J(m^2,s) on truncated weight spaces with sympy (multi-monomial m)
 F  random exact test: deg S(0,u)=max(3dP,2dQ) for 3dP!=2dQ with random G in span{1,P,Q,P^2,PQ}
"""
import random
from math import gcd
import sympy as sp

OK = True


def rep(c, msg):
    global OK
    OK = OK and bool(c)
    print(('PASS ' if c else 'FAIL ') + msg)


vN = lambda i, j: 4 * i - 19 * j
vE = lambda i, j: i - 5 * j
BOX = [(i, j) for i in range(0, 420) for j in range(0, 90)]


def datum(m):
    z, zq = [2 * x for x in m], [3 * x for x in m]
    p = (2 + z[0], 2 + 2 * z[0] + z[1], 6 + 7 * z[0] + 4 * z[1] + z[2])
    q = (3 + zq[0], 3 + 2 * zq[0] + zq[1], 9 + 7 * zq[0] + 4 * zq[1] + zq[2])
    return p, q


def window(pN, p3):
    return [(i, j) for (i, j) in BOX if vN(i, j) == -pN and vE(i, j) >= -p3]


def l0deg(pN, p3):
    return [d for d in range(0, 20) if -19 * d >= -pN and -5 * d >= -p3]


def pairs(h, p, q):
    dPs, dQs = l0deg(p[2], p[1]), l0deg(q[2], q[1])
    out = []
    for a in [None] + dPs:  # None = P0 identically 0
        for b in [None] + dQs:
            if a is None and b is None:
                continue
            # immersion: P_f(0,u)Q0'-P0'Q_f(0,u)=kappa => (P0',Q0') unit ideal
            da = 0 if a is None else a
            db = 0 if b is None else b
            if da <= 0 and db <= 0:
                continue
            if da <= 0 and db != 1:
                continue
            if db <= 0 and da != 1:
                continue
            out.append((a, b))
    return out


def Dof(a, b):
    if a is None:
        return 2 * b, False
    if b is None:
        return 3 * a, False
    if 3 * a == 2 * b:
        return None, True
    return max(3 * a, 2 * b), False


status = {}
for h in range(7, 31):
    for m1 in range(0, 5):
        for m2 in range(0, 8):
            m3 = h - 3 - 7 * m1 - 4 * m2
            if m3 < 0:
                continue
            m = (m1, m2, m3)
            p, q = datum(m)
            assert p[2] == 2 * h and q[2] == 3 * h
            WP, WQ = window(p[2], p[1]), window(q[2], q[1])
            supp = [(i, j) for (i, j) in BOX if vN(i, j) == -h and 2 * vE(i, j) >= -p[1]
                    and 3 * vE(i, j) >= -q[1]]
            if not WP or not WQ or not supp:
                status[(h, m)] = 'W'
                continue
            if len(supp) > 1:
                status[(h, m)] = 'MULTI'
                continue
            a0, b0 = supp[0]
            g0 = gcd(a0, b0)
            open_reasons = []
            for (a, b) in pairs(h, p, q):
                D, canc = Dof(a, b)
                if canc:
                    open_reasons.append('canc')
                    continue
                if g0 == 1:
                    vals = [-h - 15]
                else:
                    vals = [-h - 15] + [-jj * h // g0 for jj in range(1, 6 * g0)
                                        if jj % g0 and -6 * h < -jj * h / g0 < -h - 15]
                if min(vals) <= -19 * D:
                    open_reasons.append('pp' if min(vals) < -h - 15 else 'smallD')
            status[(h, m)] = ('OPEN(' + ','.join(sorted(set(open_reasons))) + ')'
                              if open_reasons else ('L0*' if g0 == 1 else 'PPX'))

for h in range(7, 31):
    row = [(m, s) for (hh, m), s in sorted(status.items()) if hh == h and s != 'W']
    print(f'h={h}: non-W data {row}')
rep(not any(s == 'MULTI' for s in status.values()), 'every datum h<=30 has single-monomial m-support')
rep(all(status[k] == 'W' for k in status if k[0] in (8, 9)), 'h=8,9: every datum dies at the window')
rep(sorted(m for (hh, m) in status if hh == 8) == [(0, 0, 5), (0, 1, 1)], 'h=8 data (0,0,5),(0,1,1)')
rep(sorted(m for (hh, m) in status if hh == 9) == [(0, 0, 6), (0, 1, 2)], 'h=9 data (0,0,6),(0,1,2)')
bad = [k for k in status if (k[0] <= 13 or 15 <= k[0] <= 18) and status[k].startswith('OPEN')]
rep(not bad, f'h<=13 and 15<=h<=18: no OPEN datum {bad}')
op = sorted(k for k in status if status[k].startswith('OPEN'))
print('OPEN list:', [(h, m, status[(h, m)]) for (h, m) in op])
rep(sorted({h for h, _ in op}) == [14, 19, 21, 22, 24, 25, 26, 28, 29, 30], 'OPEN h set = author table')
# TD-free statement for p_N=16 (P side only, p1=2)
allz = [(a, b, c) for a in range(3) for b in range(5) for c in range(11)
        if 6 + 7 * a + 4 * b + c == 16]
rep(all(not window(16, 2 + 2 * a + b) for a, b, c in allz), f'p_N=16 empty window for all z ({len(allz)})')

# ---- h=14 E3 structure by brute force
p, q = datum((1, 1, 0))
E3w = [(i, j) for (i, j) in BOX if vE(i, j) == -p[1] and vN(i, j) >= -p[2]]
rep(E3w[:4] == [(12, 4), (17, 5), (22, 6), (27, 7)] and all((i - 12, j - 4) == (5 * (j - 4), j - 4) for i, j in E3w),
    'h=14: E3 weight -8 monomials of P with v_N>=-28 are f^12u^4 (f^5u)^k')
rep(window(28, 8) == [(12, 4)], 'h=14: in_N P = c f^12u^4 (unique window monomial)')
rep(5 * 2 > (1 + 2 * 1 + 1) + 4, 'h=14: E3-L0* 5D>=10 > h3+4=8')

# ---- E: kernel of s -> J(m^2, s) on a truncated homogeneous space, exact over Q
f, u = sp.symbols('f u')


def Jac(A, B):
    return sp.expand(sp.diff(A, f) * sp.diff(B, u) - sp.diff(A, u) * sp.diff(B, f))


def kernel_dim(mm, w, jmax, wf, wu):
    mons = [f**i * u**j for j in range(0, jmax + 1) for i in range(0, 200)
            if wf * i + wu * j == w]
    cs = sp.symbols('c0:%d' % len(mons))
    s = sum(c * mo for c, mo in zip(cs, mons))
    img = sp.Poly(Jac(mm**2, s), f, u)
    M = sp.Matrix([[sp.diff(co, c) for c in cs] for co in img.coeffs()])
    ns = M.nullspace()
    return ns, mons


t = f**19 * u**4
for mm, j, lab in [(f**3 * u * (1 + 2 * t), 4, 'f^3u(1+2t), weight -28'),
                   (f**3 * u * (1 + t)**2, 3, 'f^3u(1+t)^2, weight -21'),
                   (f**3 * u * (1 + 2 * t), 5, 'f^3u(1+2t), weight -35')]:
    ns, mons = kernel_dim(mm, -7 * j, 1 * j + 4 * 2 * j + 4, 4, -19)
    v = sum(c * mo for c, mo in zip(ns[0], mons)) if len(ns) == 1 else None
    ok = len(ns) == 1 and sp.simplify(sp.cancel(v / mm**j)).is_number
    rep(ok, f'E: kernel of J(m^2,.) at {lab} is C*m^j (dim {len(ns)})')
# proper power: m=(f^3u(1+t))^2 at weight -21 (odd power of the root) has a kernel
root = f**3 * u * (1 + t)
ns, mons = kernel_dim(root**2, -21, 3 + 12 + 4, 4, -19)
rep(len(ns) == 1, 'E: m=(f^3u(1+t))^2: kernel at weight -21 is spanned by root^3 (pp escape real)')
# E3 grading at h=14: m_E3 = f^6u^2 phi(f^5u), phi non-square
t3 = f**5 * u
ns, mons = kernel_dim(f**6 * u**2 * (1 + t3), -12, 6 + 6 + 4, 1, -5)
rep(len(ns) == 1, 'E: E3 grading, m=f^6u^2(1+f^5u): kernel at weight -12 is C*m^3')
ns, mons = kernel_dim(f**6 * u**2 * (1 + t3)**2, -6, 3 + 6 + 4, 1, -5)
rep(len(ns) == 1, 'E: E3 grading, m=(f^3u(1+f^5u))^2: kernel at weight -6 (non-multiple of 4) nonzero')

# ---- F: random exact L0 degree of S(0,u)
random.seed(7)
bad = 0
for trial in range(60):
    dP, dQ = random.choice([(0, 1), (1, 0), (1, 1), (1, 2), (2, 1), (1, 3), (3, 1), (2, 2), (3, 4), (2, 4)])
    P0 = sum(random.randint(-9, 9) * u**k for k in range(dP)) + random.randint(1, 9) * u**dP
    Q0 = sum(random.randint(-9, 9) * u**k for k in range(dQ)) + random.randint(1, 9) * u**dQ
    lam = random.randint(1, 9)
    G = sum(random.randint(-9, 9) * g for g in [1, P0, Q0, P0**2, P0 * Q0])
    S0 = sp.Poly(sp.expand(P0**3 - lam * Q0**2 - G), u)
    bad += S0.degree() != max(3 * dP, 2 * dQ)
rep(bad == 0, 'F: deg S(0,u)=max(3dP,2dQ) in 60 random exact trials (3dP!=2dQ)')
S0 = sp.expand((u**2)**3 - (u**3 + 5 * u)**2 + 10 * (u**2)**2 + 25 * u**2)
rep(S0 == 0, 'F: nodal-cubic (u^2,u^3+5u): P0^3-Q0^2 in span{P0,P0^2} (cancellation escape)')
print('ALL PASS' if OK else 'SOME FAIL')
raise SystemExit(0 if OK else 1)
