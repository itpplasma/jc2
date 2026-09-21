# sa_basis.sage TAG "p" "q" X0RE X0IM [EPSDIV] -> data/TAG_words.py
# Straight-arm geometric basis of the x-projection of t -> (p(t), q(t)) from the base value x0 = X0RE + I*X0IM
# (Gaussian rationals).  Arm_i = straight segment x0 -> nearest vertex of a small square around the critical
# value c_i, then the square counterclockwise, then back; factors ordered by increasing argument of c_i - x0.
# Every segment braid is Sage's certified braid_in_segment (sirocco).  Extends W2's straight_basis.sage
# (blob 553faaf7) by: Gaussian-rational coefficients of p, q; the general-position margin (distance of every
# critical value to every other arm, relative to the critical-value spacing); the cusp/node label and the
# argument order of the critical values in the output.
import sys, json, os
from sage.schemes.curves.zariski_vankampen import braid_in_segment, conjugate_positive_form, discrim
tag = sys.argv[1]
K = QuadraticField(-1, "I"); IK = K.gen()
S = PolynomialRing(K, "t"); t = S.gen()
p = S(sage_eval(sys.argv[2], locals={"t": t, "I": IK})); q = S(sage_eval(sys.argv[3], locals={"t": t, "I": IK}))
x0 = QQ(sys.argv[4]) + QQ(sys.argv[5]) * IK
epsdiv = QQ(sys.argv[6]) if len(sys.argv) > 6 else QQ(6)
T = PolynomialRing(K, ["tt", "x", "y"]); tt, x, y = T.gens()
Fxy = (p(tt) - x).resultant(q(tt) - y, tt)
R = PolynomialRing(K, ["X", "Y"]); X, Y = R.gens()
F = R(Fxy(0, X, Y))
n = p.degree(); s = q.degree()
disc = discrim((F,))          # critical values (algebraic numbers)
pts = [CC(c) for c in disc]
x0c = CC(x0)
print(f"== {tag}: (n,s)=({n},{s}), critical values: {len(pts)}, base point x0 = {x0}")
def gauss(z, d=10**8):
    return QQ(round(z.real()*d))/d + QQ(round(z.imag()*d))/d * IK
approx = [gauss(c) for c in pts]
spacing = min(abs(a - b) for a in pts for b in pts if a != b)
def seg_dist(P, A, B):
    AB = B - A; t0 = ((P - A) * AB.conjugate()).real() / abs(AB)**2
    t0 = min(max(t0, 0), 1); return abs(P - (A + t0 * AB))
margin = min(seg_dist(c, x0c, cj) for i, c in enumerate(pts) for j, cj in enumerate(pts) if i != j)
dmin = min([spacing, margin] + [abs(x0c - a) for a in pts])
eps = QQ(round(float(dmin) / float(epsdiv) * 10**7)) / 10**7
print(f"   spacing {float(spacing):.5f}, arm margin {float(margin):.6f} (= {float(margin/spacing):.4f} x spacing), "
      f"min |x0-c| {float(min(abs(x0c-a) for a in pts)):.5f}, square half-side eps = {float(eps):.7f}")
assert eps > 0 and all(abs(CC(approx[i]) - pts[i]) < float(eps) / 10 for i in range(len(pts)))
G = (F,)
def seg(a, b):
    return braid_in_segment(G, a, b)
loops = []
order = sorted(range(len(pts)), key=lambda i: float(CC(pts[i] - x0c).argument()))
for i in order:
    c = approx[i]
    sq = [c + eps*(1+IK), c + eps*(-1+IK), c + eps*(-1-IK), c + eps*(1-IK)]   # ccw
    k = min(range(4), key=lambda k: abs(CC(sq[k]) - x0c))
    ring = sq[k:] + sq[:k]
    b_in = seg(x0, ring[0])
    b_sq = prod([seg(ring[m], ring[(m+1) % 4]) for m in range(4)])
    loops.append(b_in * b_sq * b_in^-1)
B = BraidGroup(n); FG = FreeGroup(n)
total = prod(loops)
delta_s = prod([B.gen(i) for i in range(n-1)])^s
try:
    conj_ok = bool(total.is_conjugated(delta_s))
except Exception as e:
    conj_ok = f"n/a ({e})"
expsum = sum(1 if a > 0 else -1 for a in total.Tietze())
print("   total braid == (s_1..s_{n-1})^s :", total == delta_s, " conjugate to it:", conj_ok, "  exponent sum:", expsum, "vs", s*(n-1))
words = [list(b.Tietze()) for b in loops]
pieces = []
for i, b in enumerate(loops):
    cpf = conjugate_positive_form(b)
    for alpha, glist in cpf:
        gam = prod(glist) if glist else B.one()
        atz = list(alpha.Tietze())
        strands = sorted(set([abs(a) for a in atz] + [abs(a) + 1 for a in atz]))
        es = sum(1 if a > 0 else -1 for a in atz)
        Xg = [list((FG.gen(a - 1) * gam^-1).Tietze()) for a in strands]
        pieces.append(dict(braid=i, strands=strands, expsum=es, alpha=atz, gamma=list(gam.Tietze()), X=Xg))
single = len(pieces) == len(loops)
print("   pieces (expsum, strands):", [(pc['expsum'], pc['strands']) for pc in pieces], " single-piece factors:", single)
def I_(o):
    if isinstance(o, dict): return {k: I_(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [I_(v) for v in o]
    if isinstance(o, (str, bool, float)): return o
    return int(o)
cv = [[float(pts[i].real()), float(pts[i].imag())] for i in order]
data = dict(name=tag, n=n, s=s, p=str(p), q=str(q), x0=str(x0), x0re=sys.argv[4], x0im=sys.argv[5],
            spacing=float(spacing), margin=float(margin), eps=float(eps), critical_values=cv,
            total_is_delta_s=bool(total == delta_s), total_conj_delta_s=conj_ok, expsum=expsum,
            single=single, words=words, pieces=pieces)
os.makedirs("data", exist_ok=True)
open(f"data/{tag}_words.py", "w").write("DATA = " + json.dumps(I_(data)) + "\n")
print(f"   wrote data/{tag}_words.py")
