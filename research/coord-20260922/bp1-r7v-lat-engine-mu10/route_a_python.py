# Route (b) in the summary naming, engine 1: Python. For each PRE-LAT SEED orbit rep
# (mu, triple g1,g2,g3 from item2/out/*.flt), extract the two adjacent local cusp pairs
# (g1,g2) and (g2,g3), recompute (U,o,nmin) [cross-check vs hurwitz.c's pairinfo label],
# restrict to the active support and compute H_1 of the branched cover via
# links_py.h1 (Fox/cellular chain complex, verbatim from bm3).
import sys
from lat_common import parse_rep, mul, supp, cusp_residues, restrict, h1

ORBITS = [
    ("mu10_orbit7978", 10, "0,1,2,3,4,6,7,9,5,8|0,1,3,6,2,5,7,4,8,9|1,3,0,5,4,2,6,7,8,9"),
    ("mu10_orbit8073", 10, "0,1,2,3,4,6,8,5,9,7|0,1,3,6,2,4,5,7,8,9|1,3,0,5,4,2,6,7,8,9"),
    ("mu11_orbit1805", 11, "0,1,2,3,4,5,7,9,6,10,8|0,1,4,5,6,2,3,7,8,9,10|1,3,0,5,4,2,6,7,8,9,10"),
]

def analyze(mu, g):
    assert len(g) == 3, "expect a 3-generator Hurwitz tuple (r=3)"
    for gi in g: assert len(gi) == mu
    out = []
    for (a, b, label) in [(g[0], g[1], "(g1,g2)"), (g[1], g[2], "(g2,g3)")]:
        U = sorted(supp(a) | supp(b))
        o, res = cusp_residues(a, b)
        nmin = min(res) if res else None
        pa, pb = restrict(a, U), restrict(b, U)
        free, tors = h1(pa, pb, nmin) if nmin else (None, None)
        out.append(dict(pair=label, U=len(U), o=o, nmin=nmin, free=free, tors=tors))
    return out

if __name__ == "__main__":
    for name, mu, rep in ORBITS:
        g = parse_rep(rep)
        res = analyze(mu, g)
        print(f"# {name} mu={mu}")
        for r in res:
            print(f"  {r['pair']}: U={r['U']} o={r['o']} nmin={r['nmin']} H1(free,tors)=({r['free']},{r['tors']})")
