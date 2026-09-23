# Code path A. Reproduces bb1-r5ii-multiprime-singular/enum_hm2.py's 1587 arithmetic survivors
# (B3, Seifert-<=2-exceptional-fibres already built into that generator), adds mu via the base
# relation of proof.md s.2, then applies the budget/Sigma bound generalized from w9r2 s.3
# (mu>=2e for one missing curve of local index e) to two missing curves M_1,M_2 of local index
# e_1,e_2: mu >= 2*max(e_1,e_2). This generalization is NEW (not yet in the repo at hM=2) --
# flagged COND/OPEN in proof.md, not asserted as an established exclusion.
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
                    if not rs: continue
                    r, s = rs[0]
                    # mu from the base relation: mu*L0/(r*s) = e1+e2-t+sum(1/A_i)
                    rhs = F(e1 + e2 - t) + sum(F(1, A) for A in cones)
                    mu_f = rhs * r * s / L0
                    if mu_f.denominator != 1: continue   # arithmetic consistency check
                    mu = int(mu_f)
                    out.append(dict(t=t, cones=cones, a1=a1, a2=a2, g=g, L0=L0, e1=e1, e2=e2,
                                     r=r, s=s, mu=mu))

print('A: base arithmetic survivors (B3 + Seifert<=2 already applied, mu integral):', len(out))

sigma = [z for z in out if z['mu'] >= 2 * max(z['e1'], z['e2'])]
killed_sigma = len(out) - len(sigma)
print('A: after budget/Sigma mu>=2*max(e1,e2) [NEW generalization, COND]:', len(sigma),
      '  killed:', killed_sigma)

survivors = sorted(sigma, key=lambda z: (z['mu'], z['L0'], z['g'], z['a1'], z['a2']))
print('A: first 10 final survivors (t,cones,a1,a2,g,L0,e1,e2,r,s,mu):')
for z in survivors[:10]:
    print(' ', (z['t'], z['cones'], z['a1'], z['a2'], z['g'], z['L0'], z['e1'], z['e2'],
                z['r'], z['s'], z['mu']))

import json
with open('research/coord-20260922/bb2-r5ii-hm2-survivors/survivors_a.json', 'w') as f:
    json.dump(survivors, f)
print('A: wrote', len(survivors), 'survivors to survivors_a.json')
