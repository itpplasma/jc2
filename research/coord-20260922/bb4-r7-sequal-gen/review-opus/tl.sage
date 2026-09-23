# Reviewer TL oracle at the checkpoint, different code path from braids.py: lassos in K'=(alpha+s^2, 1+2s^3)
# minus C, based at a point on a big circle, approached along rays through the puncture's argument;
# the braid of the roots of u^3-3xu+2y is read by Sage's braid_from_piecewise; index of the
# generated subgroup of B_3 via GAP. Also exponent sums (each lasso must be a meridian).
import sys
from sage.schemes.curves.zariski_vankampen import braid_from_piecewise
al = QQ(sys.argv[1]); CC = ComplexField(80); T.<s> = QQ[]
h = 3*s^6 - 3*al*s^4 + 4*s^3 - 3*al^2*s^2 + 1 - al^3
P = sorted([CC(r) for r, m in h.roots(CC)], key=lambda z: z.arg())
assert len(P) == 6
sep = min(abs(a - b) for a in P for b in P if a != b); r = sep/5
Rb = 1 + max(abs(p) for p in P)
def roots(sv):
    x = al + sv^2; y = 1 + 2*sv^3
    return [CC(z) for z in PolynomialRing(CC, 'u')([2*y, -3*x, 0, 1]).roots(multiplicities=False)]
def track(path):
    cur = roots(path[0]); strands = [[c] for c in cur]
    for sv in path[1:]:
        new = roots(sv); nxt = []
        for c in cur:
            d = sorted(new, key=lambda z: abs(z - c)); nxt.append(d[0])
        assert len(set(nxt)) == 3, 'ambiguous'
        mind = min(abs(a - b) for a in nxt for b in nxt if a != b)
        assert max(abs(a - b) for a, b in zip(cur, nxt)) < mind/4, 'step too big'
        cur = nxt
        for k in range(3): strands[k].append(cur[k])
    return strands
def line(a, b, n): return [a + (b - a)*k/n for k in range(n + 1)]
base = CC(Rb*exp(CC(0, -3.0)))   # argument -3 rad, below all puncture args
B = BraidGroup(3); words = []
for p in P:
    th = p.arg(); q = CC(Rb*exp(CC(0, th)))
    # base -> along big circle to q -> radially in to p + r*unit -> circle -> back
    arc = [CC(Rb*exp(CC(0, -3.0 + (th + 3.0)*k/4000))) for k in range(4001)]
    e = p + r*(q - p)/abs(q - p)
    circ = [p + (e - p)*exp(CC(0, 2*pi.n()*k/3000)) for k in range(3001)]
    path = arc + line(q, e, 6000) + circ + line(e, q, 6000) + arc[::-1]
    # the radial segment must avoid other punctures: check
    for o in P:
        if o != p: assert min(abs(z - o) for z in line(q, e, 600)) > r, 'radial hits puncture'
    st = track(path)
    assert max(min(abs(st[k][-1] - st[j][0]) for j in range(3)) for k in range(3)) < 1e-12, 'not closed'
    # braid_from_piecewise wants strands as lists of (t, re, im)
    n = len(path); pw = [[(k/(n - 1), z.real(), z.imag()) for z in stk] for k, stk in []] if False else None
    br = braid_from_piecewise([[(QQ(k)/(len(stk)-1), stk[k].real(), stk[k].imag()) for k in range(0, len(stk), 5)] + [(1, stk[-1].real(), stk[-1].imag())] for stk in st])
    b = B(br); words.append(b)
    print('puncture %s  expsum %d  braid %s' % (p.n(20), b.exponent_sum(), b.Tietze()))
H = B.subgroup(words) if hasattr(B, 'subgroup') else None
g = B.gap(); Hg = libgap.Subgroup(g, [libgap(b) for b in []]) if False else None
F = libgap.FreeGroup(2); a1, a2 = F.GeneratorsOfGroup(); Bg = F / [a1*a2*a1*(a2*a1*a2)^-1]
gs = Bg.GeneratorsOfGroup()
def tow(tz):
    w = Bg.Identity()
    for k in tz: w = w * (gs[abs(k) - 1] if k > 0 else gs[abs(k) - 1]^-1)
    return w
Hs = libgap.Subgroup(Bg, [tow(b.Tietze()) for b in words])
print('alpha', al, 'index of lasso subgroup in B_3:', libgap.Index(Bg, Hs))
