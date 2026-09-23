#!/usr/bin/env python3
"""L0* at the E3 vertex (v_E3=(1,-5), J-shift +4) for the first proper-power datum h=14, m=(1,1,0).
Run: timeout 120 python3 check_e3.py
 A E3 data: p3=2h3, q3=3h3, h3=1+2m1+m2; E3 leading monomials of P (i-5j=-p3) allowed by the N bound 4i-19j>=-2h
 B possible m_3 (weight -h3) and its proper-power status; h=14: m_3=fu(a+b f^5u), b!=0 forced by f^12u^4 in in_N P
 C E3-L0*: 5D<=h3+4 needed; D>=2 (immersion, no (2,3) cancellation at h=14) -> excluded unless phi is a square
 D table for h<=30: data surviving N-L0* (OPEN) and whether E3-L0* bites (5*Dmin>h3+4)
"""
import sympy as sp
f, u, a, b = sp.symbols('f u a b')
ok = True


def chk(c, m):
    global ok
    print(('PASS ' if c else 'FAIL ') + m)
    ok = ok and bool(c)


def e3_monos(p3, pN):
    return [(5 * j - p3, j) for j in range(0, 40) if 5 * j - p3 >= 0 and 4 * (5 * j - p3) - 19 * j >= -pN]


h, m = 14, (1, 1, 0)
h3 = 1 + 2 * m[0] + m[1]
p3, pN = 2 * h3, 2 * h
chk((p3, pN) == (8, 28), 'h=14 m=(1,1,0): (p3,pN)=(8,28), h3=4')
LP3 = e3_monos(p3, pN)
print('A: E3 weight -8 monomials of P allowed by N bound (first 4):', LP3[:4])
chk(LP3[:4] == [(12, 4), (17, 5), (22, 6), (27, 7)] and all(x == (12 + 5 * k, 4 + k) for k, x in enumerate(LP3)),
    'A: in_E3 P in span{f^(12+5k) u^(4+k)} = f^12u^4 C[f^5u] (N bound gives j>=4)')
t, b0, b1, b2 = sp.symbols('t b0 b1 b2')
# m_3 has weight -4, all monomials (5j-4,j); m_3^2 lowest j >= 4 => m_3 = f^6u^2 phi(f^5u); coefficient of f^12u^4 is phi(0)^2
phi = b0 + b1 * t + b2 * t**2
m3 = sp.expand(f**6 * u**2 * phi.subs(t, f**5 * u))
sq = sp.Poly(sp.expand(m3**2), f, u)
chk(sq.coeff_monomial(f**12 * u**4) == b0**2, 'B: m_3=f^6u^2 phi(f^5u); f^12u^4 (=in_N P, v_E3=-8) has coefficient phi(0)^2, so phi(0)!=0')
ex = sp.expand(f**6 * u**2 * (3 + f**5 * u))
fl = sp.factor_list(ex)[1]
chk(sorted(e for _, e in fl) == [1, 2, 6] or sorted(e for _, e in fl) == [1, 2, 6], 'B: phi=3+t: factors %s, exponents not all even: m_3 not a proper power' % fl)
ex2 = sp.expand(f**6 * u**2 * (1 + f**5 * u)**2)
chk(all(e % 2 == 0 for _, e in sp.factor_list(ex2)[1]), 'B: phi a square => m_3=(f^3u psi(f^5u))^2 proper power (residual subcase)')
# C: caps at h=14
dP = max(d for d in range(0, 10) if 5 * d <= p3 and 19 * d <= pN)
q3, qN = 3 * h3, 3 * h
dQ = max(d for d in range(0, 10) if 5 * d <= q3 and 19 * d <= qN)
pairs = [(x, y) for x in range(dP + 1) for y in range(dQ + 1) if (x, y) != (0, 0)
         and not (x == 0 and y != 1) and not (y == 0 and x != 1)]
Ds = [max(3 * x, 2 * y) for x, y in pairs if 3 * x != 2 * y]
chk(len(Ds) == len(pairs) and min(Ds) == 2, 'C: h=14 L0 pairs %s, none cancelling, D>=2' % pairs)
chk(5 * min(Ds) > h3 + 4, 'C: 5D=%d > h3+4=%d: E3-L0* excludes h=14 unless phi is a perfect square' % (5 * min(Ds), h3 + 4))
# D: table
print('D: OPEN data after N-L0* (h<=30) and the E3-L0* test (non-cancelling pairs only):')
for H in range(7, 31):
    for m1 in range(5):
        for m2 in range(8):
            m3_ = H - 3 - 7 * m1 - 4 * m2
            if m3_ < 0:
                continue
            H3 = 1 + 2 * m1 + m2
            P3, PN, Q3, QN = 2 * H3, 2 * H, 3 * H3, 3 * H
            wP = [j for j in range(-(-PN // 19), 4 * P3 - PN + 1) if (j + PN) % 4 == 0]
            wQ = [j for j in range(-(-QN // 19), 4 * Q3 - QN + 1) if (j + QN) % 4 == 0]
            if not wP or not wQ:
                continue
            DP = max(d for d in range(10) if 5 * d <= P3 and 19 * d <= PN)
            DQ = max(d for d in range(10) if 5 * d <= Q3 and 19 * d <= QN)
            pr = [(x, y) for x in range(DP + 1) for y in range(DQ + 1) if (x, y) != (0, 0)
                  and not (x == 0 and y != 1) and not (y == 0 and x != 1)]
            nc = [max(3 * x, 2 * y) for x, y in pr if 3 * x != 2 * y]
            jm = min(max(wP) // 2, max(wQ) // 3)
            mons = [((19 * j - H) // 4, j) for j in range(1, jm + 1) if (19 * j - H) % 4 == 0 and 19 * j >= H]
            from math import gcd
            pp = any(gcd(x, y) > 1 for x, y in mons)
            canc = any(3 * x == 2 * y for x, y in pr)
            smallN = any(19 * d <= H + 15 for d in nc)
            if pp or canc or smallN:
                e3 = all(5 * d > H3 + 4 for d in nc)
                print('  h=%d m=%s h3=%d pp=%s canc=%s smallD_N=%s E3-L0* bites on non-cancelling pairs if m_3 primitive=%s'
                      % (H, (m1, m2, m3_), H3, pp, canc, smallN, e3))
print('ALL PASS' if ok else 'SOME FAIL')
raise SystemExit(0 if ok else 1)
