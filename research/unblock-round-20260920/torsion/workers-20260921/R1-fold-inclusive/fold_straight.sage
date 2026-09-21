# fold_straight.sage NAME "p" "q" X0RE X0IM [EPSDIV] -> <outdir>/NAME_straight_<x0>_words.py  (adapted from ../R1-clean-chain/straight_basis.sage blob 553faaf7)
# Straight-arm geometric basis braid monodromy; ALL pieces (bad: expsum>=3 or higher; fold: expsum 1; node: expsum 2) are emitted.
# arm_i = segment x0 -> nearest vertex of a small square around the critical value c_i, then the square ccw, then back.
# Factors ordered by increasing argument of (c_i - x0) (counterclockwise).  Uses Sage's certified braid_in_segment (sirocco).
import sys, json
from sage.schemes.curves.zariski_vankampen import braid_in_segment, conjugate_positive_form, discrim
name = sys.argv[1]
S.<t> = QQ[]
p = S(sys.argv[2]); q = S(sys.argv[3])
K = QuadraticField(-1, "I"); IK = K.gen()
x0 = QQ(sys.argv[4]) + QQ(sys.argv[5]) * IK
epsdiv = QQ(sys.argv[6]) if len(sys.argv) > 6 else QQ(6)
T.<tt,x,y> = QQ[]
Fxy = (p(tt) - x).resultant(q(tt) - y, tt)
R.<X,Y> = QQ[]
F = R(Fxy(0, X, Y)).change_ring(K)
n = p.degree(); s = q.degree()
disc = discrim((F,))          # critical values (algebraic numbers)
pts = [CC(c) for c in disc]
print(f"== {name}: (n,s)=({n},{s}), critical values: {len(pts)}, base point x0 = {x0}")
# Gauss-rational approximations and safe epsilon
def gauss(z, d=10**8):
    return QQ(round(z.real()*d))/d + QQ(round(z.imag()*d))/d * IK
approx = [gauss(c) for c in pts]
x0c = CC(x0)
dmin = min([abs(a - b) for a in pts for b in pts if a != b] + [abs(x0c - a) for a in pts])
# distance from each point to the segments x0 -> other points
def seg_dist(P, A, B):
    AB = B - A; t0 = ((P - A) * AB.conjugate()).real() / abs(AB)**2
    t0 = min(max(t0, 0), 1); return abs(P - (A + t0 * AB))
for i, c in enumerate(pts):
    for j, cj in enumerate(pts):
        if i != j: dmin = min(dmin, seg_dist(c, x0c, cj))
eps = QQ(round(float(dmin) / float(epsdiv) * 10**6)) / 10**6
print(f"   min distance {float(dmin):.5f}, square half-side eps = {float(eps):.6f}")
assert all(abs(CC(approx[i]) - pts[i]) < float(eps) / 10 for i in range(len(pts)))
G = (F,)
def seg(a, b):
    return braid_in_segment(G, a, b)
loops = []
order = sorted(range(len(pts)), key=lambda i: float(CC(pts[i] - x0c).argument()))
for i in order:
    c = approx[i]
    sq = [c + eps*(1+IK), c + eps*(-1+IK), c + eps*(-1-IK), c + eps*(1-IK)]   # ccw
    # nearest vertex to x0
    k = min(range(4), key=lambda k: abs(CC(sq[k]) - x0c))
    ring = sq[k:] + sq[:k]
    b_in = seg(x0, ring[0])
    b_sq = prod([seg(ring[m], ring[(m+1) % 4]) for m in range(4)])
    loop = b_in * b_sq * b_in^-1
    loops.append(loop)
B = BraidGroup(n); FG = FreeGroup(n)
total = prod(loops)
delta_s = prod([B.gen(i) for i in range(n-1)])^s
try:
    conj_ok = total.is_conjugated(delta_s)
except Exception as e:
    conj_ok = f"n/a ({e})"
print("   total braid == (s_1..s_{n-1})^s :", total == delta_s, " conjugate to it:", conj_ok, "  exponent sum:", sum(1 if a>0 else -1 for a in total.Tietze()), "vs", s*(n-1))
words = [list(b.Tietze()) for b in loops]
pieces = []
for i, b in enumerate(loops):
    cpf = conjugate_positive_form(b)
    for alpha, glist in cpf:
        gam = prod(glist) if glist else B.one()
        atz = list(alpha.Tietze())
        strands = sorted(set([abs(a) for a in atz] + [abs(a) + 1 for a in atz]))
        expsum = sum(1 if a > 0 else -1 for a in atz)
        Xg = [list((FG.gen(a - 1) * gam^-1).Tietze()) for a in strands]
        pieces.append(dict(braid=i, strands=strands, expsum=expsum, alpha=atz, gamma=list(gam.Tietze()), X=Xg))
print("   pieces (expsum, strands):", [(pc['expsum'], pc['strands']) for pc in pieces], " single-piece factors:", len(pieces) == len(loops))
def I_(o):
    if isinstance(o, dict): return {k: I_(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [I_(v) for v in o]
    if isinstance(o, str): return o
    return int(o)
tag = f"{name}_straight_{sys.argv[4]}_{sys.argv[5]}".replace("/", "d").replace("-", "m")
import os; outdir = os.environ.get("FOLD_OUT", "."); open(os.path.join(outdir, f"{tag}_words.py"), "w").write("DATA = " + json.dumps(I_(dict(name=tag, n=n, s=s, p=str(p), q=str(q), x0=str(x0), words=words, pieces=pieces))) + "\n")
print(f"   wrote {tag}_words.py")
