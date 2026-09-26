# NEGATIVE CONTROL: an admissible pair LAT does NOT exclude (this packet's engine).
# bm3 s.6 type 6a (U=6,o=3): H1 = Z/(n/3), CYCLIC for every n (a genuine LAT-pass case).
# Reproduce for n=3 (H1 trivial, free rank 0) and n=9 (H1=Z/3) with mu=8, 4-cycle pairs.
import itertools
from lat_common import supp, cusp_residues, restrict, h1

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
type6a = []
for b in bs:
    U = supp(a) | supp(b)
    if len(U) != 6: continue
    o, res = cusp_residues(a, b)
    if o == 3 and res:
        type6a.append((b, min(res)))
print(f"# NEGATIVE CONTROL: U=6 o=3 (type 6a) pairs found: {len(type6a)}")
b, nmin0 = type6a[0]
Ssorted = sorted(supp(a) | supp(b))
pa, pb = restrict(a, Ssorted), restrict(b, Ssorted)
for n in (3, 9, 15):
    free, tors = h1(pa, pb, n)
    print(f"  n={n}: H1 (free,tors) = ({free},{tors})  cyclic={len(tors) <= 1}")
