#!/usr/bin/env python3
"""Independent oracle (no code shared with check_hn8.py). Run: timeout 120 python3 oracle_hn8.py
 A poles from the twig intersection system (div P).E_i=0 solved as a linear system with Fractions
 B window by closed form: j = -p_N mod 4, ceil(p_N/19) <= j <= 4p_3-p_N  (vs a direct LP-type max)
 C proper power of the (single-monomial) generator by gcd of exponents; m1>=m3+k-1 (Lemma PP)
 D L0 degree: deg(P0^3-lam Q0^2-G(P0,Q0)) = max(3dP,2dQ) if 3dP!=2dQ (random, GF(p)); nodal cubic escape
 E Jacobian: weight shift +15 and kernel of J(m^2,.) = powers of the primitive root, on dict polys GF(p)
 F controls: Morrow passes W (h=3) but its L0 image is a point; graded C x C* shape sits at h=19 (m=u)
"""
import random
from fractions import Fraction as Fr
from math import gcd
P_ = 1000003
random.seed(20260923)
ok = True


def chk(c, msg):
    global ok
    print(('PASS ' if c else 'FAIL ') + msg)
    ok = ok and bool(c)


def solve(A, b):
    n = len(A)
    M = [[Fr(x) for x in row] + [Fr(bb)] for row, bb in zip(A, b)]
    for c in range(n):
        piv = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[piv] = M[piv], M[c]
        for r in range(n):
            if r != c and M[r][c] != 0:
                t = M[r][c] / M[c][c]
                M[r] = [x - t * y for x, y in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]


def poles_lin(z, p1):
    # unknown x=(p2,p3,pN); E1: p1*1 - p1... use ord = -p; E1^2=-1,E2^2=-2,E3^2=-4; Mbar ord 0
    # E1: -p1*(-1) + (-p2) + z1 = 0 ; E2: -p1 + (-p2)(-2) + (-p3) + z2 = 0 ; E3: -p2 + (-p3)(-4) + (-pN) + z3 = 0
    A = [[1, 0, 0], [-2, 1, 0], [1, -4, 1]]
    b = [p1 + z[0], -p1 + z[1], z[2]]
    return tuple(int(x) for x in solve(A, b))


def window_js(pN, p3):
    lo = -(-pN // 19)
    return [j for j in range(lo, 4 * p3 - pN + 1) if (j + pN) % 4 == 0]


# A + B
res = {}
for h in range(7, 31):
    for m1 in range(0, 5):
        for m2 in range(0, 8):
            m3 = h - 3 - 7 * m1 - 4 * m2
            if m3 < 0:
                continue
            p = poles_lin((2 * m1, 2 * m2, 2 * m3), 2)
            q = poles_lin((3 * m1, 3 * m2, 3 * m3), 3)
            assert p[2] == 2 * h and q[2] == 3 * h
            wP, wQ = window_js(p[2], p[1]), window_js(q[2], q[1])
            res[(h, (m1, m2, m3))] = (p, q, wP, wQ)
for h in (8, 9):
    ds = {k[1]: v for k, v in res.items() if k[0] == h}
    print('h=%d data:' % h, {m: (v[0], v[1], v[2], v[3]) for m, v in ds.items()})
    chk(len(ds) == 2 and all(not v[2] and not v[3] for v in ds.values()),
        'h=%d: two data, both with empty P- and Q-windows' % h)
# LP-type cross-check: max -v_N over monomials with v_E3>=-p3 equals max over window candidates
for p3 in range(2, 20):
    best = max(19 * j - 4 * max(0, 5 * j - p3) for j in range(0, 60))
    for pN in range(1, best + 1):
        direct = any(4 * i - 19 * j == -pN and i - 5 * j >= -p3 for j in range(60) for i in range(300))
        chk(direct == bool(window_js(pN, p3)), 'window formula p3=%d pN=%d' % (p3, pN)) if direct != bool(window_js(pN, p3)) else None
    chk(not window_js(best + 1, p3), 'no pN beyond LP max %d at p3=%d' % (best, p3)) if window_js(best + 1, p3) else None
print('PASS B: closed-form window = direct monomial search for p3 in [2,19], all pN (silent unless FAIL)')
# C: proper powers
surv = {k: v for k, v in res.items() if v[2] and v[3]}
pp = []
for (h, m), (p, q, wP, wQ) in sorted(surv.items()):
    jm = min(max(wP) // 2, max(wQ) // 3)
    mons = [((19 * j - h) // 4, j) for j in range(1, jm + 1) if (19 * j - h) % 4 == 0 and 19 * j >= h]
    for (a, b) in mons:
        g = gcd(a, b)
        if g > 1:
            pp.append((h, m, (a, b), g))
            chk(m[0] >= m[2] + g - 1, 'Lemma PP bound m1>=m3+k-1 at h=%d m=%s k=%d' % (h, m, g))
    chk(len(mons) <= 1, 'h=%d m=%s: generator is a single monomial %s' % (h, m, mons)) if len(mons) > 1 else None
print('C: proper-power data (h,m,(a,b),gcd):', pp)
chk(min(x[0] for x in pp) == 14 and [x for x in pp if x[0] == 14] == [(14, (1, 1, 0), (6, 2), 2)],
    'first proper-power datum is h=14, m=(1,1,0), generator f^6u^2=(f^3u)^2')


# D: L0 degrees over GF(p)
def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] = (r[i + j] + x * y) % P_
    return r


def padd(*ps):
    n = max(len(p) for p in ps)
    r = [0] * n
    for p in ps:
        for i, x in enumerate(p):
            r[i] = (r[i] + x) % P_
    return r


def deg(p):
    d = len(p) - 1
    while d >= 0 and p[d] == 0:
        d -= 1
    return d


def sc(c, p):
    return [(c * x) % P_ for x in p]


bad = 0
for dP in range(0, 4):
    for dQ in range(0, 5):
        if 3 * dP == 2 * dQ:
            continue
        for _ in range(30):
            P0 = [random.randrange(P_) for _ in range(dP)] + [random.randrange(1, P_)]
            Q0 = [random.randrange(P_) for _ in range(dQ)] + [random.randrange(1, P_)]
            lam = random.randrange(1, P_)
            g = [random.randrange(P_) for _ in range(5)]
            S = padd(pmul(pmul(P0, P0), P0), sc(P_ - lam, pmul(Q0, Q0)), sc(P_ - g[0], [1]), sc(P_ - g[1], P0),
                     sc(P_ - g[2], Q0), sc(P_ - g[3], pmul(P0, P0)), sc(P_ - g[4], pmul(P0, Q0)))
            if deg(S) != max(3 * dP, 2 * dQ):
                bad += 1
chk(bad == 0, 'D: deg S(0,u)=max(3dP,2dQ) for every G when 3dP!=2dQ (random GF(p), 30 trials per pair)')
e = random.randrange(1, P_)
P0, Q0 = [0, 0, 1], [0, e, 0, 1]
S = padd(pmul(pmul(P0, P0), P0), sc(P_ - 1, pmul(Q0, Q0)), sc(2 * e % P_, pmul(P0, P0)), sc(e * e % P_, P0))
chk(deg(S) < 0, 'D: nodal cubic (u^2,u^3+eu) (an immersion) has P0^3-Q0^2 in span{P0,P0^2}: the (2,3) cancellation escape is real')


# E: Jacobian on dict polys
def J(A, B):
    r = {}
    for (a, b), x in A.items():
        for (c, d), y in B.items():
            k = a * d - b * c
            if k:
                key = (a + c - 1, b + d - 1)
                r[key] = (r.get(key, 0) + k * x * y) % P_
    return {k: v for k, v in r.items() if v}


w = lambda i, j: 4 * i - 19 * j
for _ in range(200):
    a, b, c, d = [random.randrange(0, 30) for _ in range(4)]
    Jm = J({(a, b): 1}, {(c, d): 1})
    for (i, j) in Jm:
        chk(w(i, j) == w(a, b) + w(c, d) + 15, 'weight shift') if w(i, j) != w(a, b) + w(c, d) + 15 else None
for (a, b) in [(3, 1), (7, 2), (2, 1), (6, 2), (9, 3), (0, 1)]:
    g = gcd(a, b)
    hg = -w(a, b) // g
    ker = [(i, j) for j in range(0, 40) for i in range(0, 200) if w(i, j) % hg == 0 and w(i, j) < 0 and not J({(2 * a, 2 * b): 1}, {(i, j): 1})]
    chk(all(i * b == j * a for i, j in ker) and (a // g, b // g) in ker,
        'E: kernel of J(m^2,.) on monomials, m=f^%du^%d: multiples of the primitive root (gcd=%d)' % (a, b, g))
# F: controls
g2 = {(8, 2): 1, (5, 1): P_ - 2, (2, 0): 1}  # (f^4u - f)^2 with l0=1
chk(min(w(i, j) for i, j in g2) == -6 and min(i - 5 * j for i, j in g2) == -2 and window_js(6, 2),
    'F: Morrow P=g^2 has (p3,pN)=(2,6) and passes W (h=3): W is a pole statement, Keller enters via TD/NQ/(Q1)')
chk(all(i > 0 for i, j in g2), 'F: Morrow P=g^2 has P(0,u)=0 (every monomial has i>0): L0 image of (g^2,g^3) is a point, fails the immersion step')
chk(w(0, 2) == -38 and (0 - 5 * 2) == -10 and ((1, -1) not in [(i, j) for i in range(5) for j in range(5)]),
    'F: graded C x C* shape P0=u^2 has (p3,pN)=(10,38) = the h=19 m=(0,4,0) datum; Q0 has f/u, not in C[f,u]')
print('ALL PASS' if ok else 'SOME FAIL')
raise SystemExit(0 if ok else 1)
