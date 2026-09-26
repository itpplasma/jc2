# Independent reviewer oracle (integer arithmetic only, no Fractions; loops a1,a2 then
# L0 from the cleared form of (4.4''), cones last-checked).  For every class
# (t,cones,a1,a2,g,L0,e1,e2) it enumerates ALL admissible (r,s), not only the smallest.
# Window of enum_hm2.py: a_j<=40, cones in 2..13, g in 2..12, L0>=5.
from math import gcd, prod
from itertools import combinations_with_replacement as cwr
import json, sys
classes = {}
for t in (0, 1, 2):
    for cones in cwr(range(2, 14), t):
        if t == 2 and gcd(*cones) != 1: continue
        D = prod(cones); SD = sum(D // A for A in cones)   # D*sum 1/A
        for a1 in range(1, 41):
            for a2 in range(1, 41):
                if t + (a1 > 1) + (a2 > 1) > 2: continue
                L0 = D*a1*a2*t - a1*a2*SD + D*a2 + D*a1          # Pi*(t-sum1/A+1/a1+1/a2)
                if L0 < 5 or (L0-1) % a2 or (1 - D*a1) % a2: continue
                pairs = [(r, L0-r) for r in range(2, (L0+1)//2) if 2*r < L0 and gcd(r, L0-r) == 1
                         and all(r % A == 0 or (L0-r) % A == 0 for A in cones)]
                if not pairs: continue
                for g in range(2, 13):
                    if (g*L0-1) % a1 or (1 - g*D*a2) % a1: continue
                    e1, e2 = (g*L0-1)//a1, (L0-1)//a2
                    if e1 < g+1: continue
                    mus = []
                    for r, s in pairs:           # mu*L0*D = r*s*(D(e1+e2-t)+SD)
                        num = r*s*(D*(e1+e2-t)+SD)
                        if num % (L0*D) == 0: mus.append((r, s, num//(L0*D)))
                    classes[(t, cones, a1, a2, g, L0, e1, e2)] = (pairs, mus)
N = len(classes)
print('classes (tuple, any r,s):', N)
first_int = sum(1 for k, (p, m) in classes.items() if m and m[0][:2] == p[0])
print('classes with integral mu at smallest (r,s):', first_int, ' with integral mu at some (r,s):', sum(1 for v in classes.values() if v[1]))
print('classes with >1 admissible (r,s):', sum(1 for v in classes.values() if len(v[0]) > 1))
def surv(bound, only_first):
    out = set()
    for k, (p, m) in classes.items():
        mm = [x for x in m if (not only_first) or x[:2] == p[0]]
        if any(mu >= bound(k[6], k[7]) for _, _, mu in mm): out.add(k)
    return out
S1 = surv(lambda a, b: 2*max(a, b), True);  print('2max, smallest (r,s) only :', len(S1))
S2 = surv(lambda a, b: 2*max(a, b), False); print('2max, any (r,s)           :', len(S2))
S3 = surv(lambda a, b: 2*(a+b), True);      print('2(e1+e2), smallest (r,s)  :', len(S3))
S4 = surv(lambda a, b: 2*(a+b), False);     print('2(e1+e2), any (r,s)       :', len(S4))
A = json.load(open(sys.argv[1]))
SA = set((z['t'], tuple(z['cones']), z['a1'], z['a2'], z['g'], z['L0'], z['e1'], z['e2']) for z in A)
print('author set == S1:', SA == S1, ' |S2-S1| (killed at smallest but revived):', len(S2 - S1))
ex = sorted(S2 - S1, key=lambda k: k[5])[:3]
for k in ex: print('  revived', k, 'pairs/mu:', [x for x in classes[k][1]][:4])
print('max L0:', max(k[5] for k in classes))
