"""Independent enumerator of Orevkov's equations (8)-(15), degrees from (16).

Source: Orevkov, "Counter-examples to the Jacobian conjecture at infinity",
literature/orevkov-2001-jci-e.pdf, pp. 12-13 (read from the rendered page images):
  (8)  gcd(D1,R1) = gcd(D2,R2) = 1
  (9)  -Q2 = R2 - R1 D1 D2
  (10) -x Qt2 = St1 - St2 Dt1 Dt2
  (11) D1 = d1 Dt1, D2 = d2 Dt2, Qt2/Q2 = n1/m2 = n2/m1',  St2 = n2/m = n/m2'
  (12) k0 R1 = d1 + k1 D1 = m1' + k1' = m1,  d2 + k2 D2 = m2
  (13) m1' = k1 + k0,  m2' = k2 + 1
  (14) Dt1 St1 / x = (n1/m1) R1 D1,  Dt2 Qt2 St2 / St1 = (n2/m2) Q2 D2
  (15) x = a + n
  (16) deg P = k0 Dt1 Dt2 + a D1 D2,  deg Q = k1 Dt1 Dt2 + Dt2 + a R1 D2
All integers positive, R1, R2 > 1.  N = m1 n1.
Written without reading or importing the pole-count packet's family.py.

Parametrisation (derived here, every equation re-checked at the end):
  (11)+(14b) give n1 = m d2 St1, then (14a) gives m1 = m x d1 d2 R1, so
  N = m^2 x d1 d2^2 R1 St1.  (12) gives k1 Dt1 = m x d2 R1 - 1.  (15) with a >= 1
  gives 1 <= n <= x-1; (11),(13) give n = (k2+1) St2 and St2 (1 + k2 Dt2) = St1 m1'.
  Then Qt2 from (10), Q2 from Qt2 m2 = n1 Q2, R2 from (9).
"""
import sys
from fractions import Fraction as F
from math import gcd


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def check_all(s):
    """Return list of violated equations (empty = genuine solution)."""
    v = s
    bad = []
    ints = ['R1', 'R2', 'D1', 'D2', 'Dt1', 'Dt2', 'Q2', 'Qt2', 'St1', 'St2', 'x', 'a', 'n', 'm',
            'm1', 'm2', 'n1', 'n2', 'm1p', 'm2p', 'd1', 'd2', 'k0', 'k1', 'k1p', 'k2']
    for k in ints:
        if not (isinstance(v[k], int) and v[k] >= 1):
            bad.append('positivity ' + k)
    if not (v['R1'] > 1 and v['R2'] > 1):
        bad.append('R>1')
    if gcd(v['D1'], v['R1']) != 1 or gcd(v['D2'], v['R2']) != 1:
        bad.append('(8)')
    if -v['Q2'] != v['R2'] - v['R1'] * v['D1'] * v['D2']:
        bad.append('(9)')
    if -v['x'] * v['Qt2'] != v['St1'] - v['St2'] * v['Dt1'] * v['Dt2']:
        bad.append('(10)')
    if not (v['D1'] == v['d1'] * v['Dt1'] and v['D2'] == v['d2'] * v['Dt2']
            and F(v['Qt2'], v['Q2']) == F(v['n1'], v['m2']) == F(v['n2'], v['m1p'])
            and F(v['St2']) == F(v['n2'], v['m']) == F(v['n'], v['m2p'])):
        bad.append('(11)')
    if not (v['k0'] * v['R1'] == v['d1'] + v['k1'] * v['D1'] == v['m1p'] + v['k1p'] == v['m1']
            and v['d2'] + v['k2'] * v['D2'] == v['m2']):
        bad.append('(12)')
    if not (v['m1p'] == v['k1'] + v['k0'] and v['m2p'] == v['k2'] + 1):
        bad.append('(13)')
    if not (F(v['Dt1'] * v['St1'], v['x']) == F(v['n1'], v['m1']) * v['R1'] * v['D1']
            and F(v['Dt2'] * v['Qt2'] * v['St2'], v['St1']) == F(v['n2'], v['m2']) * v['Q2'] * v['D2']):
        bad.append('(14)')
    if v['x'] != v['a'] + v['n']:
        bad.append('(15)')
    return bad


def solutions(N):
    out = []
    for m in divisors(N):
        if N % (m * m):
            continue
        r1 = N // (m * m)
        for d2 in divisors(r1):
            if r1 % (d2 * d2):
                continue
            r2 = r1 // (d2 * d2)
            for x in divisors(r2):
                r3 = r2 // x
                for d1 in divisors(r3):
                    r4 = r3 // d1
                    for R1 in divisors(r4):
                        if R1 < 2:
                            continue
                        St1 = r4 // R1
                        m1 = m * x * d1 * d2 * R1
                        n1 = m * d2 * St1
                        k0 = m1 // R1
                        T = m * x * d2 * R1 - 1          # = k1 * Dt1
                        if T < 1:
                            continue
                        for Dt1 in divisors(T):
                            k1 = T // Dt1
                            D1 = d1 * Dt1
                            if gcd(D1, R1) != 1:
                                continue
                            m1p = k1 + k0
                            k1p = m1 - m1p
                            if k1p < 1:
                                continue
                            for n in range(1, x):
                                a = x - n
                                for k2 in range(1, n):
                                    if n % (k2 + 1):
                                        continue
                                    St2 = n // (k2 + 1)
                                    num = St1 * m1p
                                    if num % St2:
                                        continue
                                    t = num // St2 - 1
                                    if t < 1 or t % k2:
                                        continue
                                    Dt2 = t // k2
                                    D2 = d2 * Dt2
                                    m2 = d2 + k2 * D2
                                    m2p = k2 + 1
                                    q = St2 * Dt1 * Dt2 - St1
                                    if q <= 0 or q % x:
                                        continue
                                    Qt2 = q // x
                                    if (Qt2 * m2) % n1:
                                        continue
                                    Q2 = Qt2 * m2 // n1
                                    R2 = R1 * D1 * D2 - Q2
                                    if Q2 < 1 or R2 < 2:
                                        continue
                                    if (m * St2) % 1:
                                        continue
                                    n2 = m * St2
                                    s = dict(R1=R1, R2=R2, D1=D1, D2=D2, Dt1=Dt1, Dt2=Dt2, Q2=Q2, Qt2=Qt2,
                                             St1=St1, St2=St2, x=x, a=a, n=n, m=m, m1=m1, m2=m2, n1=n1,
                                             n2=n2, m1p=m1p, m2p=m2p, d1=d1, d2=d2, k0=k0, k1=k1, k1p=k1p,
                                             k2=k2, N=N)
                                    bad = check_all(s)
                                    if bad:
                                        continue
                                    s['degP'] = k0 * Dt1 * Dt2 + a * D1 * D2
                                    s['degQ'] = k1 * Dt1 * Dt2 + Dt2 + a * R1 * D2
                                    out.append(s)
    return out


def main():
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    allsol = []
    for N in range(1, NMAX + 1):
        allsol += solutions(N)
    print('Orevkov (8)-(15), N <= %d: %d solutions' % (NMAX, len(allsol)))
    # positive controls from Orevkov p. 13
    first = [s for s in allsol if s['N'] < 9]
    print('control: solutions with N < 9 (Orevkov: none):', len(first))
    s9 = [s for s in allsol if s['N'] == 9]
    print('control: N = 9 solutions (Orevkov: unique, (17), degrees 48,64):',
          [(s['R1'], s['D1'], s['Dt1'], s['m1'], s['n1'], s['Qt2'], s['n'], s['R2'], s['D2'], s['Dt2'],
            s['m2'], s['n2'], s['Q2'], s['a'], s['degP'], s['degQ']) for s in s9])
    ex = [s for s in allsol if (s['R1'], s['D1'], s['Dt1'], s['m1'], s['n1'], s['Qt2'], s['n'],
                                s['R2'], s['D2'], s['Dt2'], s['m2'], s['n2'], s['Q2'], s['a'])
          == (3, 20, 20, 21, 1, 17, 4, 112, 3, 3, 4, 2, 68, 3)]
    print('control: section-3 example (N = 21) found:', len(ex) == 1,
          [(s['degP'], s['degQ']) for s in ex])
    keys = ['N', 'm', 'x', 'a', 'n', 'd1', 'd2', 'R1', 'D1', 'Dt1', 'k0', 'k1', 'k1p', 'R2', 'D2', 'Dt2',
            'k2', 'St1', 'St2', 'Q2', 'Qt2']
    small = sorted([s for s in allsol if max(s['degP'], s['degQ']) < 100],
                   key=lambda s: (max(s['degP'], s['degQ']), s['N']))
    print('solutions with max(deg P, deg Q) < 100: %d' % len(small))
    for s in small:
        print('  deg (%d,%d) | %s' % (s['degP'], s['degQ'], ' '.join('%s=%s' % (k, s[k]) for k in keys)))
    alld = {frozenset((s['degP'], s['degQ'])) for s in allsol}
    for d in [(64, 48), (75, 50), (84, 56), (99, 66)]:
        print('Moh case %s among degree pairs (N <= %d)? %s' % (d, NMAX, frozenset(d) in alld))
    mid = sorted([s for s in allsol if 125 <= max(s['degP'], s['degQ']) <= 150],
                 key=lambda s: (max(s['degP'], s['degQ']), s['N']))
    print('solutions with max degree in [125,150]: %d' % len(mid))
    for s in mid:
        print('  deg (%d,%d) | %s' % (s['degP'], s['degQ'], ' '.join('%s=%s' % (k, s[k]) for k in keys)))
    # how large N must be for max deg <= 150 among those found
    print('largest N among solutions with max deg <= 150:',
          max([s['N'] for s in allsol if max(s['degP'], s['degQ']) <= 150] or [None]))


def solutions_by_degree(DMAX):
    """Second, N-free enumeration: every solution with max(deg P, deg Q) <= DMAX.
    Bounds from (16): k0 Dt1 Dt2 + a D1 D2 <= DMAX and k1 Dt1 Dt2 + Dt2 + a R1 D2 <= DMAX.
    Uses k0 = m x d1 d2 (from m1 = k0 R1 = m x d1 d2 R1) to recover m, x."""
    out = []
    for Dt1 in range(1, DMAX + 1):
        for Dt2 in range(1, DMAX // Dt1 + 1):
            for d1 in range(1, DMAX // (Dt1 * Dt2) + 1):
                D1 = d1 * Dt1
                for d2 in range(1, DMAX // (D1 * Dt2) + 1):
                    D2 = d2 * Dt2
                    for a in range(1, DMAX // (D1 * D2) + 1):
                        for k0 in range(1, (DMAX - a * D1 * D2) // (Dt1 * Dt2) + 1):
                            for R1 in range(2, DMAX // (a * D2) + 1):
                                if gcd(D1, R1) != 1:
                                    continue
                                m1 = k0 * R1
                                if (m1 - d1) % D1 or m1 - d1 <= 0:
                                    continue
                                k1 = (m1 - d1) // D1
                                if k1 * Dt1 * Dt2 + Dt2 + a * R1 * D2 > DMAX:
                                    continue
                                m1p = k1 + k0
                                k1p = m1 - m1p
                                if k1p < 1:
                                    continue
                                if k0 % (d1 * d2):
                                    continue
                                for m in divisors(k0 // (d1 * d2)):
                                    x = k0 // (d1 * d2 * m)
                                    n = x - a
                                    if n < 1:
                                        continue
                                    for k2 in range(1, n):
                                        if n % (k2 + 1):
                                            continue
                                        St2 = n // (k2 + 1)
                                        num = St2 * (1 + k2 * Dt2)
                                        if num % m1p:
                                            continue
                                        St1 = num // m1p
                                        n1 = m * d2 * St1
                                        m2 = d2 + k2 * D2
                                        q = St2 * Dt1 * Dt2 - St1
                                        if q <= 0 or q % x:
                                            continue
                                        Qt2 = q // x
                                        if (Qt2 * m2) % n1:
                                            continue
                                        Q2 = Qt2 * m2 // n1
                                        R2 = R1 * D1 * D2 - Q2
                                        s = dict(R1=R1, R2=R2, D1=D1, D2=D2, Dt1=Dt1, Dt2=Dt2, Q2=Q2, Qt2=Qt2,
                                                 St1=St1, St2=St2, x=x, a=a, n=n, m=m, m1=m1, m2=m2, n1=n1,
                                                 n2=m * St2, m1p=m1p, m2p=k2 + 1, d1=d1, d2=d2, k0=k0, k1=k1,
                                                 k1p=k1p, k2=k2, N=m1 * n1)
                                        if Q2 < 1 or check_all(s):
                                            continue
                                        s['degP'] = k0 * Dt1 * Dt2 + a * D1 * D2
                                        s['degQ'] = k1 * Dt1 * Dt2 + Dt2 + a * R1 * D2
                                        out.append(s)
    return out


def compare(DMAX=150, NMAX=300):
    byN = [s for N in range(1, NMAX + 1) for s in solutions(N) if max(s['degP'], s['degQ']) <= DMAX]
    byD = solutions_by_degree(DMAX)
    key = lambda s: tuple(sorted(s.items()))
    A, B = {key(s) for s in byN}, {key(s) for s in byD}
    print('\nN-free enumeration, max deg <= %d: %d solutions; N-bounded (N <= %d): %d; identical sets: %s'
          % (DMAX, len(B), NMAX, len(A), A == B))
    print('  max N among degree-bounded solutions:', max(s['N'] for s in byD))
    print('  degree pairs:', sorted({(s['degP'], s['degQ']) for s in byD}, key=lambda d: max(d)))


if __name__ == '__main__':
    main()
    compare(150, 300)
