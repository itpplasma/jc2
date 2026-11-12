"""Reviewer re-implementation (no import of family.py or orevkov_degrees.py) of the integer conditions that the
pole-count packet's enumerator transcribes from Orevkov's equations (8)-(15), and two independent searches:
  (1) a scan over all N <= NMAX of the conditions as stated, recording every solution and its degrees;
  (2) a degree-driven search for prescribed (degP, degQ) whose parameter bounds come only from crude
      inequalities that follow directly from the degree formulas (no use of the claimed factorisation).
The claimed factorisation degP = D1 D2 (m x + a), degQ = R1 D2 (m x + a) is checked symbolically and on every
solution found."""
import sys
from math import gcd
import sympy as sp

def divs(n):
    return [d for d in range(1, n + 1) if n % d == 0]

def complete(m, x, d1, d2, R1, S1, Dt1, k2, S2):
    """Apply the stated conditions to one full parameter choice; return the solution dict or None."""
    if R1 < 2 or x < 1:
        return None
    m1 = m * x * d1 * d2 * R1; n1 = m * d2 * S1; k0 = m * x * d1 * d2
    T = m * x * d2 * R1 - 1
    if T < 1 or T % Dt1:
        return None
    k1 = T // Dt1; D1 = d1 * Dt1
    if gcd(D1, R1) != 1:
        return None
    m1p = k1 + k0; k1p = m1 - m1p
    if k1p < 0 or not (1 <= k2 < x and 1 <= S2 < x):
        return None
    n = S2 * (k2 + 1); a = x - n
    if a < 1:
        return None
    num = S1 * m1p
    if num % S2:
        return None
    v = num // S2 - 1
    if v <= 0 or v % k2:
        return None
    Dt2 = v // k2; D2 = d2 * Dt2; m2 = d2 * (1 + k2 * Dt2)
    t = S2 * Dt1 * Dt2 - S1
    if t <= 0 or t % x:
        return None
    Qt2 = t // x
    if (Qt2 * m2) % n1:
        return None
    Q2 = Qt2 * m2 // n1; R2 = R1 * D1 * D2 - Q2
    if R2 < 2 or gcd(D2, R2) != 1:
        return None
    degP = k0 * Dt1 * Dt2 + a * D1 * D2
    degQ = k1 * Dt1 * Dt2 + Dt2 + a * R1 * D2
    N = m * m * x * d1 * d2 * d2 * R1 * S1
    return dict(N=N, m=m, x=x, a=a, n=n, d1=d1, d2=d2, R1=R1, S1=S1, S2=S2, k2=k2, D1=D1, Dt1=Dt1,
                D2=D2, Dt2=Dt2, k0=k0, k1=k1, degP=degP, degQ=degQ)

def scan(NMAX):
    """All solutions with N <= NMAX, looping over N's factorisation N = m^2 d2^2 x d1 R1 S1."""
    sols = []
    for N in range(1, NMAX + 1):
        for m in divs(N):
            if N % (m * m): continue
            for d2 in divs(N // (m * m)):
                if N % ((m * d2) ** 2): continue
                rest = N // (m * d2) ** 2
                for x in divs(rest):
                    if x < 3: continue          # k2, S2 in [1, x-1] with a = x - S2(k2+1) >= 1 needs x >= 3
                    for d1 in divs(rest // x):
                        for R1 in divs(rest // (x * d1)):
                            S1 = rest // (x * d1 * R1)
                            T = m * x * d2 * R1 - 1
                            if R1 < 2 or T < 1: continue
                            for Dt1 in divs(T):
                                for k2 in range(1, x):
                                    for S2 in range(1, x):
                                        s = complete(m, x, d1, d2, R1, S1, Dt1, k2, S2)
                                        if s: sols.append(s)
    return sols

def by_degrees(DP, DQ):
    """Degree-driven search. Crude bounds valid for every solution of the stated conditions:
       degP >= k0 Dt1 = m x d1 d2 Dt1 (as Dt2 >= 1) and degQ >= k1 Dt1 Dt2 >= k1 Dt1 = m x d2 R1 - 1;
       degP is k0 Dt1 Dt2 + a d1 d2 Dt1 Dt2, so Dt2 = degP / (d1 d2 Dt1 (m x + a)) is forced, and S1 is then
       forced by S1 m1p = S2 (k2 Dt2 + 1)."""
    out = []
    for m in range(1, DP + 1):
        for x in range(3, DP // m + 1):
            for d1 in range(1, DP // (m * x) + 1):
                for d2 in range(1, DP // (m * x * d1) + 1):
                  for Dt1 in range(1, DP // (m * x * d1 * d2) + 1):
                    for R1 in range(2, (DQ + 1) // (m * x * d2) + 1):
                        T = m * x * d2 * R1 - 1
                        if T % Dt1: continue
                        if True:
                            k0 = m * x * d1 * d2; k1 = T // Dt1
                            for k2 in range(1, x):
                                for S2 in range(1, x):
                                    a = x - S2 * (k2 + 1)
                                    if a < 1: break
                                    den = d1 * d2 * Dt1 * (m * x + a)
                                    if DP % den: continue
                                    Dt2 = DP // den
                                    m1p = k1 + k0
                                    if (S2 * (k2 * Dt2 + 1)) % m1p: continue
                                    S1 = S2 * (k2 * Dt2 + 1) // m1p
                                    s = complete(m, x, d1, d2, R1, S1, Dt1, k2, S2)
                                    if s and (s['degP'], s['degQ']) == (DP, DQ) and s['Dt2'] == Dt2:
                                        out.append(s)
    return out

if __name__ == '__main__':
    # symbolic check of the factorisation
    m, x, d1, d2, Dt1, Dt2, R1, a = sp.symbols('m x d1 d2 Dt1 Dt2 R1 a', positive=True)
    k0 = m * x * d1 * d2; k1 = (m * x * d2 * R1 - 1) / Dt1
    dP = k0 * Dt1 * Dt2 + a * d1 * Dt1 * d2 * Dt2; dQ = k1 * Dt1 * Dt2 + Dt2 + a * R1 * d2 * Dt2
    print('symbolic: degP - D1 D2 (m x + a) =', sp.simplify(dP - d1 * Dt1 * d2 * Dt2 * (m * x + a)),
          '; degQ - R1 D2 (m x + a) =', sp.simplify(dQ - R1 * d2 * Dt2 * (m * x + a)))
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    sols = scan(NMAX)
    bad = sum(1 for s in sols if s['degP'] != s['D1'] * s['D2'] * (s['m'] * s['x'] + s['a'])
              or s['degQ'] != s['R1'] * s['D2'] * (s['m'] * s['x'] + s['a']))
    n60 = sum(1 for s in sols if s['N'] <= 60)
    print('scan N <= %d: %d solutions (%d with N <= 60); factorisation failures: %d' % (NMAX, len(sols), n60, bad))
    key = lambda s: (s['N'], s['a'], s['n'], s['S1'], s['D1'], s['D2'], s['k0'], s['k1'])
    for mm in range(2, 8):
        for DP, DQ in [(28 * (3 * mm - 1), 28 * mm), (28 * mm, 28 * (3 * mm - 1))]:
            fromscan = sorted(set(key(s) for s in sols if (s['degP'], s['degQ']) == (DP, DQ)))
            fromdeg = sorted(set(key(s) for s in by_degrees(DP, DQ)))
            print((DP, DQ), 'degree-driven:', fromdeg, '| scan N<=%d:' % NMAX, fromscan,
                  '| agree' if fromscan == fromdeg else '| DIFFER')
