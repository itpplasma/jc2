# validate_transport.sage TAG_A TAG_B [MOVES] -- two straight-arm bases of the same curve from base values x_a, x_b.
# Computes the transport braid tau = braid_in_segment(x_a, x_b) (sirocco) and tests whether the factorization at x_b
# equals the factorization at x_a conjugated by tau (same chamber, MOVES empty) or the Hurwitz-moved factorization
# (MOVES = "pos:sign,pos:sign,..." applied to A's factorization, W2 chain.Basis.move convention) conjugated by tau
# (adjacent chambers).  Both conjugation conventions are tried; prints which one holds.
import sys, json, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])) if len(sys.argv[0]) else ".", "../R1-clean-chain"))
from sage.schemes.curves.zariski_vankampen import braid_in_segment
def load(tag):
    txt = open(f"data/{tag}_words.py").read(); return json.loads(txt[txt.index("=") + 1:])
A, Bd = load(sys.argv[1]), load(sys.argv[2])
moves = [(int(m.split(":")[0]), int(m.split(":")[1])) for m in sys.argv[3].split(",")] if len(sys.argv) > 3 and sys.argv[3] else []
K = QuadraticField(-1, "I"); IK = K.gen()
S = PolynomialRing(K, "t"); t = S.gen()
p = S(sage_eval(A["p"].replace("^", "**"), locals={"t": t, "I": IK})); q = S(sage_eval(A["q"].replace("^", "**"), locals={"t": t, "I": IK}))
T = PolynomialRing(K, ["tt", "x", "y"]); tt, x, y = T.gens()
R = PolynomialRing(K, ["X", "Y"]); X, Y = R.gens()
Fxy = (p(tt) - x).resultant(q(tt) - y, tt); Fc = R(Fxy(0, X, Y))
xa = QQ(A["x0re"]) + QQ(A["x0im"]) * IK; xb = QQ(Bd["x0re"]) + QQ(Bd["x0im"]) * IK
tau = braid_in_segment((Fc,), xa, xb)
n = A["n"]; Bn = BraidGroup(n)
wa = [Bn(w) for w in A["words"]]; wb = [Bn(w) for w in Bd["words"]]
# Hurwitz moves on A's words (chain.Basis.move convention: +1: (a,b)->(b, b^-1 a b); -1: (a,b)->(a b a^-1, a))
for pos, sgn in moves:
    a, b = wa[pos], wa[pos + 1]
    wa[pos], wa[pos + 1] = (b, b^-1 * a * b) if sgn > 0 else (a * b * a^-1, a)
def rot(lst, k): return lst[k:] + lst[:k]
res = []
for k in range(len(wa)):
    c1 = [tau^-1 * w * tau for w in rot(wa, k)]; c2 = [tau * w * tau^-1 for w in rot(wa, k)]
    if c1 == wb: res.append(f"rotation {k}: B == tau^-1 A tau")
    if c2 == wb: res.append(f"rotation {k}: B == tau A tau^-1")
print(f"{sys.argv[1]} -> {sys.argv[2]} moves={moves}: tau = {tau.Tietze()}; ", res if res else "NO conjugation relation found")
