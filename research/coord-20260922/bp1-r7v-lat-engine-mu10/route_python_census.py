# Route (b), Python engine (LAT/MLAT scale-up of bm3 pairs_py.py + links_py.py from
# 4-cycles/U in {5,6} to 5-cycles/U in {7} at mu=10,11, r=3 meridian type [5]).
# Fix a = (0,1,2,3,4) (a 5-cycle); b ranges over ALL 5-cycles in S_mu; for each adjacent
# pair (a,b) with the target U, compute (o, nmin) and, when it matches the orbit's
# reported type U.o.nmin, compute H_1 of the branched cover link over EVERY such pair
# (not just one), exactly as bm3 Lemma L5 does, to certify the H_1 value is pair-independent.
import sys, itertools
from lat_common import mul, supp, cusp_residues, restrict, h1

def id_perm(mu): return tuple(range(mu))

def cyc(mu, c):
    p = list(range(mu))
    for i in range(len(c)): p[c[i]] = c[(i + 1) % len(c)]
    return tuple(p)

def fivecycles(mu):
    out = set()
    for S in itertools.combinations(range(mu), 5):
        s0 = S[0]
        for rest in itertools.permutations(S[1:]):
            out.add(cyc(mu, (s0,) + rest))
    return out

def run(mu, targetU):
    a = cyc(mu, (0, 1, 2, 3, 4))
    bs = fivecycles(mu)
    tally = {}
    h1set = {}
    for b in bs:
        U = supp(a) | supp(b)
        if len(U) != targetU: continue
        o, res = cusp_residues(a, b)
        if not res: continue
        nmin = min(res)
        key = (len(U), o, nmin)
        tally[key] = tally.get(key, 0) + 1
        if key not in h1set: h1set[key] = set()
        if True:  # compute every pair; no sample cutoff
            Ssorted = sorted(U)
            pa, pb = restrict(a, Ssorted), restrict(b, Ssorted)
            free, tors = h1(pa, pb, nmin)
            h1set[key].add((free, tuple(tors)))
    return tally, h1set

if __name__ == "__main__":
    mu = int(sys.argv[1]); targetU = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    tally, h1set = run(mu, targetU)
    print(f"# mu={mu} a fixed 5-cycle, b ranges over all 5-cycles in S_{mu}, U={targetU} pairs")
    for key in sorted(tally):
        print(f"  U={key[0]} o={key[1]} nmin={key[2]} : #pairs={tally[key]} H1(free,tors) over all pairs = {sorted(h1set[key])}")
