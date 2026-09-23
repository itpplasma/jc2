# Second reviewer path (Fractions, loops L0 outer, solves (4.4'') for a2 given a1): counts
# (class,(r,s)) pairs and classes under the Sigma bounds, all admissible (r,s).
from fractions import Fraction as F
from math import gcd, prod
from itertools import combinations_with_replacement as cwr
P = {}
for t in (0, 1, 2):
    for cones in cwr(range(2, 14), t):
        if t == 2 and gcd(*cones) != 1: continue
        D = prod(cones); c = F(t) - sum(F(1, A) for A in cones)
        for L0 in range(5, 1000):
            pairs = [(r, L0-r) for r in range(2, L0) if r < L0-r and gcd(r, L0-r) == 1
                     and all(r % A == 0 or (L0-r) % A == 0 for A in cones)]
            if not pairs: continue
            for a1 in range(1, 41):
                # L0 = D a1 a2 c + D a2 + D a1  =>  a2 (D a1 c + D) = L0 - D a1
                den = D*a1*c + D
                if den == 0: continue
                a2 = F(L0 - D*a1) / den
                if a2.denominator != 1 or not 1 <= a2 <= 40: continue
                a2 = int(a2)
                if t + (a1 > 1) + (a2 > 1) > 2 or (L0-1) % a2 or (1-D*a1) % a2: continue
                for g in range(2, 13):
                    if (g*L0-1) % a1 or (1-g*D*a2) % a1: continue
                    e1, e2 = (g*L0-1)//a1, (L0-1)//a2
                    if g > e1-1: continue
                    for r, s in pairs:
                        mu = (F(e1+e2-t) + sum(F(1, A) for A in cones)) * r * s / L0
                        if mu.denominator == 1:
                            P[(t, cones, a1, a2, g, L0, e1, e2, r, s)] = int(mu)
cl = lambda S: len(set(k[:8] for k in S))
print('pairs:', len(P), 'classes:', cl(P))
for name, b in (('2max', lambda k: 2*max(k[6], k[7])), ('2(e1+e2)', lambda k: 2*(k[6]+k[7]))):
    S = [k for k, mu in P.items() if mu >= b(k)]
    print(name, 'surviving pairs:', len(S), ' surviving classes:', cl(S))
