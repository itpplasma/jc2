"""Independent re-implementation of GGHV17a Algorithm 1 (possible last lower corners, PLLC),
arXiv:1708.07936v1 p. 3, plus the vertical-shift arithmetic of result.md section 4.
Directions (rho,sigma) in [(0,-1),(1,-1)[ are encoded by t = rho/(-sigma) in [0,1); the GGV order
on that interval is the order of t (checked: (0,-1) -> 0 < (1,-2) -> 1/2 < (1,-1) -> 1).
The b-loop bound b <= (2a - sqrt(4a-3) - 1)/2 is used in the exact form (2a-2b-1)^2 >= 4a-3.
Does not import triage.py."""
from fractions import Fraction as F
from math import gcd, isqrt


def pllc(xmax):
    best_t = {}                     # (a,b) -> t of the recorded direction (rho,sigma)_{a,b}
    for a in range(1, xmax + 1):
        b = 0
        while 2 * a - 2 * b - 1 >= 0 and (2 * a - 2 * b - 1) ** 2 >= 4 * a - 3:
            if b == 0:
                best_t[(a, b)] = F(0)
            elif a > 2 * b:
                best_t[(a, b)] = F(1, 2)
            else:
                cur = F(1)
                for (r, s), trs in best_t.items():
                    if not (r < a and s < b and r - s < a - b):
                        continue
                    N1, N2 = gcd(a - r, b - s), gcd(r, s)
                    rho, sig = (b - s) // N1, (r - a) // N1
                    t = F(rho, -sig)
                    v = rho * a + sig * b
                    if v < rho:
                        continue
                    theta = v // gcd(rho + sig, v)
                    if trs < t < cur and (theta <= N1 or N2 % theta == 0):
                        cur = t
                if cur < 1:
                    best_t[(a, b)] = cur
            b += 1
    return set(best_t)


if __name__ == '__main__':
    for X in (60, 100):
        PL = pllc(X)
        print('PLLC(xmax=%d): %d points' % (X, len(PL)))
    PL = pllc(100)
    # negative controls: Prop. 3.29, p(n',n'-1) never a possible last lower corner
    bad = [(p * n, p * (n - 1)) for n in range(2, 101) for p in range(1, 101) if p * n <= 100 and (p * n, p * (n - 1)) in PL]
    print('Prop. 3.29 points p(n,n-1) with a <= 100 found in PLLC:', bad or 'none')
    print('GGV16 Rem. 3.31 points (2,1),(3,2),(6,3),(8,4) in PLLC:', [(c, c in PL) for c in [(2, 1), (3, 2), (6, 3), (8, 4)]])
    # positive controls: GGV16 Remark 3.28, (n^2+n+1, n^2) IS a possible last lower corner (a <= 2b for n >= 2)
    pos = [(n * n + n + 1, n * n) for n in range(1, 10) if n * n + n + 1 <= 100]
    print('GGV16 Rem. 3.28 positive controls (must all be True):', [(c, c in PL) for c in pos])
    assert all(c in PL for c in pos) and not bad
    # points used by the vertical-shift test
    for c in [(8, 4), (9, 3), (9, 6), (12, 3), (12, 6), (8, 8), (9, 9)]:
        print('  point %s: in PLLC = %s; a > 2b (Rem. 3.19, automatic) = %s; of form p(n,n-1) = %s'
              % (c, c in PL, c[0] > 2 * c[1] > 0, any(c == (p * n, p * (n - 1)) for n in range(2, 20) for p in range(1, 20))))

    # vertical-shift arithmetic, regenerated from the printed chains (GGHV17a p. 28)
    print('\nvertical-shift arithmetic (GGV17 Thm 7.6 (3),(7),(8) as quoted; mult-e root shifts st/m to (a1, d e))')
    rows = [('(8,32),(8,28),(11/4,7)', (8, 32), (8, 28), (F(11, 4), 7), (3, 2)),
            ('(8,40),(8,28),(11/4,7)', (8, 40), (8, 28), (F(11, 4), 7), (3, 2)),
            ('(9,27),(9,24),(11/3,8)', (9, 27), (9, 24), (F(11, 3), 8), (2, 3)),
            ('(9,36),(9,24),(11/3,8)', (9, 36), (9, 24), (F(11, 3), 8), (2, 3)),
            ('(12,36),(12,33),(11/3,8)', (12, 36), (12, 33), (F(11, 3), 8), (2, 3)),
            ('(12,36),(12,30),(16/3,10),(11/6,3)', (12, 36), (12, 30), (F(16, 3), 10), (3, 2))]
    printed_A0A1 = {((8, 32), (8, 28)), ((8, 40), (8, 28)), ((9, 27), (9, 24)), ((9, 36), (9, 24)),
                    ((12, 36), (12, 33)), ((12, 36), (12, 30))}   # all printed chains whose A1 has the x of A0

    def partitions(k, mx=None):
        mx = k if mx is None else mx
        if k == 0:
            yield ()
            return
        for i in range(min(k, mx), 0, -1):
            for rest in partitions(k - i, i):
                yield (i,) + rest

    for name, A0, A1, A2, mn in rows:
        # direction of the edge through A1 and A2
        dx, dy = F(A1[0]) - A2[0], F(A1[1]) - A2[1]
        slope = dy / dx                       # edge vector (1, slope); normal (slope, -1) scaled
        rho, sig = slope.numerator, -slope.denominator
        assert rho * A1[0] + sig * A1[1] == rho * A2[0] + sig * A2[1]
        vA1 = rho * A1[0] + sig * A1[1]
        q0 = F(rho + sig, vA1).denominator
        D = gcd(gcd(*A0), gcd(*A1))
        degs = (mn[0] * sum(A0), mn[1] * sum(A0))
        print('%s (m,n)=%s degrees %s: next edge (%d,%d), v(A1)=%d, p0/q0=%s, q0=%d, D=%d'
              % (name, mn, degs, rho, sig, vA1, F(rho + sig, vA1), q0, D))
        closed = True
        for d in [d for d in range(1, D + 1) if D % d == 0 and d % q0 == 0]:
            assert A1[0] % d == 0 and A1[1] % d == 0 and (A0[1] - A1[1]) % d == 0
            degr = (A0[1] - A1[1]) // d
            for pat in partitions(degr):
                # maximality of d: R = x^(a1/d) y^(b1/d) r(y) must not be a proper power
                g = gcd(gcd(A1[0] // d, A1[1] // d), 0)
                for e in pat:
                    g = gcd(g, e)
                if g > 1:
                    print('   d=%d roots %s: R a proper power (d not maximal)' % (d, pat))
                    continue
                outs = []
                kill = False
                for e in sorted(set(pat)):
                    S = (A1[0], d * e)
                    if S[0] > S[1]:
                        st = 'in PLLC' if S in PL else 'NOT in PLLC'
                        kill |= S not in PL
                    elif S[0] == S[1]:
                        st = 'diagonal'
                    else:
                        st = 'above; chain %s->%s printed: %s' % (A0, S, (A0, S) in printed_A0A1)
                        kill |= (A0, S) not in printed_A0A1
                    outs.append('e=%d -> %s %s' % (e, S, st))
                closed &= kill
                print('   d=%d deg r=%d roots %-10s %s => %s' % (d, degr, pat, '; '.join(outs), 'EXCLUDED' if kill else 'survives'))
        print('   => row', 'CLOSED' if closed else 'not closed')
