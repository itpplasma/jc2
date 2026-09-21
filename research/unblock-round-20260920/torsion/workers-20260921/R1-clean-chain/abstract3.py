# abstract3.py s B HB -- all abstract factorizations (S1S2)^s = P_a^3 P_a'^3 P_b^2 [P_b'^2] (n=3, s=4 or 5)
# with cusp slopes of height <= B; for each, BFS its Hurwitz orbit (slope height <= HB) and report whether
# a clean element (|det(cusp slopes)| = 1) is reached.  For s=5 the second node slope is enumerated with height <= B too.
import sys; sys.path.insert(0, '.')
from psl3 import *
from math import gcd
s, B, HB = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
target = braid_mat([1, 2] * s)
prim = [(a, b) for a in range(0, B+1) for b in range(-B, B+1) if gcd(abs(a), abs(b)) == 1 and (a > 0 or (a == 0 and b > 0))]
def node_slope(M):
    sk = slope_of(M)
    return sk[0] if sk and sk[1] == 2 else None
facts = []
for a in prim:
    for ap in prim:
        M = mm(minv(mm(P(a, 3), P(ap, 3))), target)
        if s == 4:
            b = node_slope(M)
            if b: facts.append(((a, 3), (ap, 3), (b, 2)))
        else:
            for b in prim:
                M2 = mm(minv(P(b, 2)), M)
                bp = node_slope(M2)
                if bp: facts.append(((a, 3), (ap, 3), (b, 2), (bp, 2)))
print(f"s={s}: factorizations with cusp (and node) slopes of height <= {B}: {len(facts)}; clean among them: {sum(1 for f in facts if clean(f))}")
# group by Hurwitz orbit reachability (bounded)
undecided = []; reached = 0
orbit_of = {}
for f in facts:
    if f in orbit_of: continue
    seen = {f}; frontier = [f]; found = clean(f)
    while frontier and len(seen) < 200000:
        new = []
        for t in frontier:
            for pos in range(len(t)-1):
                for sg in (1, -1):
                    u = hurwitz(t, pos, sg)
                    if height(u) > HB or u in seen: continue
                    seen.add(u); new.append(u)
                    if clean(u): found = True
        frontier = new
    for t in seen: orbit_of[t] = (f, found)
    if found: reached += 1
    else: undecided.append((f, len(seen)))
print(f"s={s}: bounded orbits started: {reached + len(undecided)}, with a clean element: {reached}, without (within height {HB}): {len(undecided)}")
for f, sz in undecided[:12]:
    print("   no clean element found:", f, "orbit size within bound", sz)
