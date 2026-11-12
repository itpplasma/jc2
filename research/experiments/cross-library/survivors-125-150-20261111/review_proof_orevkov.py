"""Independent re-enumeration of Orevkov's equations (8)-(16) (jci-e.pdf pp. 12-13, read from
the rendered page images), written without reusing family.py.

Variables loop over the degree-bounded quantities directly; every printed equation is then
checked literally with exact fractions, including both halves of (14) and all of (11).
Positivity: all introduced integers > 0 (Orevkov p. 12), R1, R2 > 1.  k1' = 0 is reported
separately, since family.py admits it.
"""
from fractions import Fraction as F
from math import gcd
import sys

BOUND = int(sys.argv[1]) if len(sys.argv) > 1 else 100   # max(deg P, deg Q) < BOUND


def sols(bound):
    out = []
    for a in range(1, bound):
        for Dt1 in range(1, bound):
            for Dt2 in range(1, bound):
                if Dt1 * Dt2 + a * Dt1 * Dt2 >= bound:      # k0>=1, d1=d2=1 minimal
                    break
                for d1 in range(1, bound):
                    D1 = d1 * Dt1
                    if Dt1 * Dt2 + a * D1 * Dt2 >= bound:
                        break
                    for d2 in range(1, bound):
                        D2 = d2 * Dt2
                        if Dt1 * Dt2 + a * D1 * D2 >= bound:
                            break
                        for k0 in range(1, bound):
                            degP = k0 * Dt1 * Dt2 + a * D1 * D2
                            if degP >= bound:
                                break
                            for R1 in range(2, bound):
                                if Dt2 + a * R1 * D2 >= bound:
                                    break
                                m1 = k0 * R1                       # (12) k0 R1 = m1
                                if (m1 - d1) % D1:
                                    continue
                                k1 = (m1 - d1) // D1               # (12) d1 + k1 D1 = m1
                                if k1 < 1:
                                    continue
                                degQ = k1 * Dt1 * Dt2 + Dt2 + a * R1 * D2
                                if degQ >= bound:
                                    continue
                                if gcd(D1, R1) != 1:
                                    continue
                                m1p = k1 + k0                      # (13)
                                k1p = m1 - m1p                     # (12)
                                if k1p < 0:
                                    continue
                                for m in range(1, k0 + 1):
                                    if k0 % (m * d1 * d2):
                                        continue
                                    x = k0 // (m * d1 * d2)        # consequence of (14a), (11), (14b); rechecked below
                                    for k2 in range(1, x):
                                        m2p = k2 + 1               # (13)
                                        m2 = d2 + k2 * D2          # (12)
                                        for S2 in range(1, x):
                                            n = S2 * m2p           # (11) S2 = n / m2'
                                            if a + n != x:         # (15)
                                                continue
                                            n2 = m * S2            # (11) S2 = n2 / m
                                            # S1 is the remaining free unknown; bounded by (10)
                                            for S1 in range(1, S2 * Dt1 * Dt2):
                                                if (S2 * Dt1 * Dt2 - S1) % x:
                                                    continue
                                                Qt2 = (S2 * Dt1 * Dt2 - S1) // x   # (10)
                                                if Qt2 < 1:
                                                    continue
                                                # (14a) gives n1 from the other data
                                                n1f = F(Dt1 * S1, x) * F(m1, R1 * D1)
                                                if n1f.denominator != 1:
                                                    continue
                                                n1 = int(n1f)
                                                # (11) Qt2/Q2 = n1/m2 = n2/m1'
                                                if F(n1, m2) != F(n2, m1p):
                                                    continue
                                                Q2f = F(Qt2 * m2, n1)
                                                if Q2f.denominator != 1:
                                                    continue
                                                Q2 = int(Q2f)
                                                R2 = R1 * D1 * D2 - Q2          # (9)
                                                if R2 < 2 or gcd(D2, R2) != 1:  # (8), R2 > 1
                                                    continue
                                                # literal rechecks of every printed relation
                                                assert -Q2 == R2 - R1 * D1 * D2
                                                assert -x * Qt2 == S1 - S2 * Dt1 * Dt2
                                                assert F(Qt2, Q2) == F(n1, m2) == F(n2, m1p)
                                                assert F(S2) == F(n2, m) == F(n, m2p)
                                                assert k0 * R1 == d1 + k1 * D1 == m1p + k1p == m1
                                                assert d2 + k2 * D2 == m2
                                                assert F(Dt1 * S1, x) == F(n1, m1) * R1 * D1
                                                if F(Dt2 * Qt2 * S2, S1) != F(n2, m2) * Q2 * D2:
                                                    continue                    # (14b)
                                                assert x == a + n
                                                out.append(dict(degP=degP, degQ=degQ, N=m1 * n1, m=m, a=a, n=n, x=x,
                                                                R1=R1, D1=D1, Dt1=Dt1, d1=d1, R2=R2, D2=D2, Dt2=Dt2,
                                                                d2=d2, m1=m1, n1=n1, m2=m2, n2=n2, Q2=Q2, Qt2=Qt2,
                                                                S1=S1, S2=S2, k0=k0, k1=k1, k1p=k1p, k2=k2))
    return out


if __name__ == '__main__':
    S = sols(BOUND)
    print('independent enumeration, max(deg P, deg Q) < %d: %d solutions' % (BOUND, len(S)))
    keys = ['N', 'm', 'a', 'n', 'x', 'R1', 'D1', 'd1', 'R2', 'D2', 'd2', 'm1', 'n1', 'm2', 'n2', 'Q2', 'Qt2', 'S1', 'S2', 'k0', 'k1', 'k1p', 'k2']
    for s in sorted(S, key=lambda s: (max(s['degP'], s['degQ']), s['N'])):
        print('  (%d,%d) ' % (s['degP'], s['degQ']) + ' '.join('%s=%s' % (k, s[k]) for k in keys))
    print('distinct unordered degree pairs:', sorted({tuple(sorted((s['degP'], s['degQ']))) for s in S}))
    print('with k1p >= 1 only:', sorted({tuple(sorted((s['degP'], s['degQ']))) for s in S if s['k1p'] >= 1}))
