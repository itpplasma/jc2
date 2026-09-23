# hM=2, corner 1 singular (g>=2), corner 2 smooth. Arithmetic filter of Proposition H2 (proof.md s.3).
# a1=(g L0-1)/e1, a2=(L0-1)/e2; t+[a1>1]+[a2>1]<=2; L0=Pi*(t-sum1/A+1/a1+1/a2), Pi=D a1 a2;
# framings integral: a1 | 1-g D a2, a2 | 1-D a1; B3: g<=e1-1; cone orders divide r or s, gcd(r,s)=1, 2<=r<s.
from fractions import Fraction as F
from math import gcd, prod
from itertools import combinations_with_replacement as cwr
from collections import Counter
out = []
for t in (0, 1, 2):
    for cones in cwr(range(2, 14), t):
        if t == 2 and gcd(*cones) != 1: continue
        D = prod(cones)
        for a1 in range(1, 41):
            for a2 in range(1, 41):
                if t + (a1 > 1) + (a2 > 1) > 2: continue
                Pi = D * a1 * a2
                L0 = Pi * (t - sum(F(1, A) for A in cones) + F(1, a1) + F(1, a2))
                if L0.denominator != 1 or L0 < 5: continue
                L0 = int(L0)
                if (L0 - 1) % a2: continue
                if (1 - D * a1) % a2 or (1 - D * a2) % 1: continue
                for g in range(2, 13):
                    if (g * L0 - 1) % a1 or (1 - g * D * a2) % a1: continue
                    e1, e2 = (g * L0 - 1) // a1, (L0 - 1) // a2
                    if g > e1 - 1: continue
                    rs = [(r, L0 - r) for r in range(2, L0) if r < L0 - r and gcd(r, L0 - r) == 1
                          and all(r % A == 0 or (L0 - r) % A == 0 for A in cones)]
                    if rs: out.append((t, cones, a1, a2, g, L0, e1, e2, rs[0]))
print('hM=2 one-singular-corner arithmetic survivors:', len(out))
print('by (t,[a1>1],[a2>1]):', sorted(Counter((z[0], z[2] > 1, z[3] > 1) for z in out).items()))
for z in sorted(out, key=lambda z: (z[5], z))[:12]: print(z)
