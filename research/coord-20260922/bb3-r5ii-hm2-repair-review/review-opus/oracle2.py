# Fresh reviewer oracle (integer-only, different code path from verify.py/enum_hm2.py).
# Outer loop: (t, cones) then (r,s) grouped by L0 = r+s; a2 ranges over divisors of L0-1;
# a1 SOLVED from (4.4'') cleared of denominators: L0 = a1*a2*N + D*(a1+a2),
# N = t*D - sum(D/A); g SOLVED from a1 | g*L0 - 1 by a modular inverse (not searched).
# Window = enum_hm2 contract: t<=2, cones in 2..13 (t=2: coprime), a_j<=40, 2<=g<=12.
import json, sys
from math import gcd, prod
from itertools import combinations_with_replacement as cwr
LMAX = 1200  # a priori bound: t=1 gives L0 = a(2A-1)+A <= 1013; t=2 <= 599; t=0 <= 80
P = {}  # (t,cones,a1,a2,g,L0,e1,e2,r,s) -> mu
for t in range(3):
    for cones in cwr(range(2, 14), t):
        if t == 2 and gcd(*cones) != 1: continue
        D = prod(cones); SA = sum(D // A for A in cones); N = t * D - SA
        for L0 in range(5, LMAX):
            pairs = [(r, L0 - r) for r in range(2, (L0 + 1) // 2) if gcd(r, L0) == 1
                     and all(r % A == 0 or (L0 - r) % A == 0 for A in cones)]
            if not pairs: continue
            for a2 in range(1, 41):
                if (L0 - 1) % a2: continue
                den = a2 * N + D; num = L0 - D * a2
                if den == 0 or num % den: continue
                a1 = num // den
                if not 1 <= a1 <= 40: continue
                if t + (a1 > 1) + (a2 > 1) > 2: continue
                if (1 - D * a1) % a2: continue
                if a1 == 1: gs = range(2, 13)
                else:
                    if gcd(L0, a1) != 1: continue
                    g0 = pow(L0, -1, a1); gs = [g for g in range(2, 13) if g % a1 == g0 % a1]
                for g in gs:
                    if (1 - g * D * a2) % a1: continue
                    e1 = (g * L0 - 1) // a1; e2 = (L0 - 1) // a2
                    assert e1 * a1 == g * L0 - 1
                    if not g <= e1 - 1: continue
                    for r, s in pairs:
                        num_mu = r * s * ((e1 + e2 - t) * D + SA)
                        if num_mu % (D * L0): P[(t, cones, a1, a2, g, L0, e1, e2, r, s)] = None
                        else: P[(t, cones, a1, a2, g, L0, e1, e2, r, s)] = num_mu // (D * L0)
cls = lambda K: set(k[:8] for k in K)
C = cls(P); integ = {k: m for k, m in P.items() if m is not None}
out = {'classes': len(C), 'pairs': len(P), 'integral_pairs': len(integ), 'maxL0': max(k[5] for k in C)}
for name, b in (('2(e1+e2)', lambda k: 2 * (k[6] + k[7])), ('2max', lambda k: 2 * max(k[6], k[7]))):
    S = {k for k, m in integ.items() if m >= b(k)}
    out[name] = {'surv_pairs': len(S), 'surv_classes': len(cls(S)), 'fail_classes': len(C - cls(S))}
S = {k: m for k, m in integ.items() if m >= 2 * (k[6] + k[7])}
mn = min(S.values()); out['min_mu'] = mn
out['min_mu_pairs'] = sorted(str(k) for k, m in S.items() if m == mn)
fl = [(k[8], k[9], m) for k, m in P.items() if k[:8] == (0, (), 1, 4, 2, 5, 9, 1)]
out['flagship_pairs'] = fl
json.dump({'surv_classes': sorted(map(str, cls(S))), 'base': sorted(map(str, C))},
          open(sys.argv[1], 'w'))
print(json.dumps(out, indent=0))
