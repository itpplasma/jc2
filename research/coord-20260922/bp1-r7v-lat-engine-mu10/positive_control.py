# POSITIVE CONTROL: reproduce mu=8 SA8 with THIS packet's engine (lat_common.h1/cusp_residues),
# independent of bm3's pairs_py.py/links_py.py code (same method, rewritten). Fixed a=4-cycle in
# S_8, b ranges over all 4-cycles, U=5 target, expect o=5, nmin=5, H1=(free=0, tors=[2,2]).
import itertools
from lat_common import mul, supp, cusp_residues, restrict, h1

def cyc(mu, c):
    p = list(range(mu))
    for i in range(len(c)): p[c[i]] = c[(i + 1) % len(c)]
    return tuple(p)

def fourcycles(mu):
    out = set()
    for S in itertools.combinations(range(mu), 4):
        s0 = S[0]
        for rest in itertools.permutations(S[1:]):
            out.add(cyc(mu, (s0,) + rest))
    return out

mu = 8
a = cyc(mu, (0, 1, 2, 3))
bs = fourcycles(mu)
tally = {}
h1set = {}
for b in bs:
    U = supp(a) | supp(b)
    if len(U) != 5: continue
    o, res = cusp_residues(a, b)
    if not res: continue
    nmin = min(res)
    key = (len(U), o, nmin)
    tally[key] = tally.get(key, 0) + 1
    Ssorted = sorted(U)
    pa, pb = restrict(a, Ssorted), restrict(b, Ssorted)
    free, tors = h1(pa, pb, nmin)
    h1set.setdefault(key, set()).add((free, tuple(tors)))
print(f"# POSITIVE CONTROL mu=8 U=5 4-cycle pairs (this packet's engine)")
for key in sorted(tally):
    print(f"  U={key[0]} o={key[1]} nmin={key[2]} #pairs={tally[key]} H1={sorted(h1set[key])}")
print("expected (bm3 Lemma L5): U=5 o=5 nmin=5 #pairs=16 H1=[(0, (2, 2))]")
