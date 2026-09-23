# Code path B (independent of A): different loop order and different derivation route.
# A loops (t,cones,a1,a2,g) and derives L0 then (r,s) then mu.
# B loops (r,s,cones,g,e2) -- i.e. starts from the Seifert base data L0=r+s and the SMOOTH
# corner's local index e2 -- derives a2, then e1 by solving (4.4'') directly for a1 given
# Pi=D*a1*a2, instead of searching a1. Cross-checks A's survivor set exactly (as sets of
# tuples with mu attached), not merely its count.
from fractions import Fraction as F
from math import gcd, prod
from itertools import combinations_with_replacement as cwr
import json

out = []
for t in (0, 1, 2):
    for cones in cwr(range(2, 14), t):
        if t == 2 and gcd(*cones) != 1: continue
        D = prod(cones)
        for L0 in range(5, 1000):
            rs = [(r, L0 - r) for r in range(2, L0) if r < L0 - r and gcd(r, L0 - r) == 1
                  and all(r % A == 0 or (L0 - r) % A == 0 for A in cones)]
            if not rs: continue
            r, s = rs[0]
            if (L0 - 1) % 1: continue
            for a2 in range(1, 41):
                if (L0 - 1) % a2: continue
                e2 = (L0 - 1) // a2
                if e2 < 1: continue
                # (4.4''): L0 = D*a1*a2*(t - sum1/A + 1/a1 + 1/a2)
                # => L0/(D*a2) = a1*(t - sum1/A + 1/a2) + 1
                # => a1*(t - sum1/A + 1/a2) = L0/(D*a2) - 1
                base = F(t) - sum(F(1, A) for A in cones) + F(1, a2)
                if base == 0: continue
                a1_f = (F(L0, D * a2) - 1) / base
                if a1_f.denominator != 1 or a1_f <= 0: continue
                a1 = int(a1_f)
                if a1 > 40: continue
                if t + (a1 > 1) + (a2 > 1) > 2: continue
                for g in range(2, 13):
                    if (g * L0 - 1) % a1: continue
                    e1 = (g * L0 - 1) // a1
                    if g > e1 - 1: continue
                    # framing integrality
                    if (1 - D * a1) % a2 or (1 - g * D * a2) % a1: continue
                    rhs = F(e1 + e2 - t) + sum(F(1, A) for A in cones)
                    mu_f = rhs * r * s / L0
                    if mu_f.denominator != 1: continue
                    mu = int(mu_f)
                    out.append(dict(t=t, cones=cones, a1=a1, a2=a2, g=g, L0=L0, e1=e1, e2=e2,
                                     r=r, s=s, mu=mu))

print('B: base arithmetic survivors:', len(out))
sigma = [z for z in out if z['mu'] >= 2 * max(z['e1'], z['e2'])]
print('B: after budget/Sigma mu>=2*max(e1,e2):', len(sigma), '  killed:', len(out) - len(sigma))

def key(z):
    return (z['t'], tuple(z['cones']), z['a1'], z['a2'], z['g'], z['L0'], z['e1'], z['e2'], z['mu'])

with open('research/coord-20260922/bb2-r5ii-hm2-survivors/survivors_a.json') as f:
    A = json.load(f)
setA = set(key(z) for z in A)
setB = set(key(z) for z in sigma)
print('A\\B (in A not B):', len(setA - setB), ' B\\A (in B not A):', len(setB - setA))
print('symmetric-difference sample:', list((setA ^ setB))[:5])
print('MATCH' if setA == setB else 'MISMATCH')
