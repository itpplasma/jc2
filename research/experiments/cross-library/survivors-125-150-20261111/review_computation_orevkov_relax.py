"""Which single relaxation of Orevkov's printed (8)-(15) produces Moh's (75,50) or (84,56)?
N-free enumeration with degree bound from (16), as in review_computation_orevkov.solutions_by_degree,
with one positivity condition relaxed at a time. Uses only the reviewer's own code."""
import sys
from math import gcd

DMAX = 100


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def run(relax):
    found = set()
    amin = 0 if 'a>=0' in relax else 1
    k1min = 0 if 'k1>=0' in relax else 1
    k1pmin = 0 if "k1'>=0" in relax else 1
    k2min = 0 if 'k2>=0' in relax else 1
    R2min = 1 if 'R2>=1' in relax else 2
    for Dt1 in range(1, DMAX + 1):
        for Dt2 in range(1, DMAX // Dt1 + 1):
            for d1 in range(1, DMAX // (Dt1 * Dt2) + 1):
                D1 = d1 * Dt1
                for d2 in range(1, DMAX // (D1 * Dt2) + 1):
                    D2 = d2 * Dt2
                    for a in range(amin, DMAX // (D1 * D2) + 1):
                        for k0 in range(1, (DMAX - a * D1 * D2) // (Dt1 * Dt2) + 1):
                            if k0 % (d1 * d2):
                                continue
                            R1 = 1
                            while True:
                                R1 += 1
                                m1 = k0 * R1
                                if a * R1 * D2 > DMAX or ((m1 - d1) // D1) * Dt1 * Dt2 > DMAX:
                                    break
                                if gcd(D1, R1) != 1 or (m1 - d1) % D1 or m1 - d1 < k1min * D1:
                                    continue
                                k1 = (m1 - d1) // D1
                                if k1 * Dt1 * Dt2 + Dt2 + a * R1 * D2 > DMAX:
                                    continue
                                m1p = k1 + k0
                                if m1 - m1p < k1pmin:
                                    continue
                                for m in divisors(k0 // (d1 * d2)):
                                    x = k0 // (d1 * d2 * m)
                                    n = x - a
                                    if n < 1:
                                        continue
                                    for k2 in range(k2min, n):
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
                                        if St1 < 1 or q <= 0 or q % x:
                                            continue
                                        Qt2 = q // x
                                        if (Qt2 * m2) % n1:
                                            continue
                                        Q2 = Qt2 * m2 // n1
                                        R2 = R1 * D1 * D2 - Q2
                                        if Q2 < 1 or R2 < R2min or gcd(D2, R2) != 1:
                                            continue
                                        dP = k0 * Dt1 * Dt2 + a * D1 * D2
                                        dQ = k1 * Dt1 * Dt2 + Dt2 + a * R1 * D2
                                        if max(dP, dQ) < DMAX:
                                            found.add((dP, dQ))
    return found


if __name__ == '__main__':
    for relax in [(), ("k1'>=0",), ('a>=0',), ('R2>=1',), ('k1>=0',), ('k2>=0',),
                  ("k1'>=0", 'a>=0', 'R2>=1', 'k1>=0', 'k2>=0')]:
        f = run(relax)
        moh = [d for d in [(64, 48), (75, 50), (84, 56), (99, 66)] if d in f or d[::-1] in f]
        print('relaxation %-45s: degree pairs < %d: %s ; Moh cases hit: %s'
              % (', '.join(relax) or 'none', DMAX, sorted(f), moh))
        sys.stdout.flush()
