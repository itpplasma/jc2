# bm_words.sage NAME "p(t)" "q(t)"  -> NAME_words.py  (pure-Python data: n, factor braid words,
# local pieces with (alpha, gamma) from Sage's conjugate_positive_form, X_t generators, clusters)
import sys, json
from sage.schemes.curves.zariski_vankampen import braid_monodromy, conjugate_positive_form
name = sys.argv[1]
S.<t> = QQ[]
p = S(sys.argv[2]); q = S(sys.argv[3])
T.<tt,x,y> = QQ[]
Fxy = (p(tt) - x).resultant(q(tt) - y, tt)
R.<X,Y> = QQ[]
F = R(Fxy(0, X, Y))
n = p.degree(); s = q.degree()
pp = p.derivative(); qp = q.derivative()
print(f"== {name}: deg p={n}, deg q={s}, gcd={gcd(n,s)}, no-fold={(qp % pp)==0}, irreducible={len(F.factor())==1}")
bm, dic, dv, d = braid_monodromy(F)
assert d == n
B = BraidGroup(n); FG = FreeGroup(n)
words = [list(b.Tietze()) for b in bm]
prod_word = list(prod(bm).Tietze())
# check total braid vs (s_1...s_{n-1})^s
delta_s = prod([B.gen(i) for i in range(n-1)])^s
print("   total braid == (s_1..s_{n-1})^s :", prod(bm) == delta_s, "   exponent sum:", sum(1 if a>0 else -1 for a in prod_word), "vs", s*(n-1))
pieces = []
for i, b in enumerate(bm):
    cpf = conjugate_positive_form(b)
    for alpha, glist in cpf:
        gam = prod(glist) if glist else B.one()
        atz = list(alpha.Tietze())
        strands = sorted(set([abs(a) for a in atz] + [abs(a) + 1 for a in atz]))
        expsum = sum(1 if a > 0 else -1 for a in atz)
        Xg = [list((FG.gen(a - 1) * gam^-1).Tietze()) for a in strands]
        pieces.append(dict(braid=i, strands=strands, expsum=expsum, alpha=atz, gamma=list(gam.Tietze()), X=Xg))
        print("     piece: braid", i, "strands", strands, "expsum", expsum, "alpha", alpha, "single" if len(cpf)==1 else "MULTI")
def I(o):
    if isinstance(o, dict): return {k: I(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [I(v) for v in o]
    if isinstance(o, str): return o
    return int(o)
data = I(dict(name=name, n=n, s=s, p=str(p), q=str(q), words=words, pieces=pieces))
open(f"{name}_words.py", "w").write("DATA = " + json.dumps(data) + "\n")
print(f"   wrote {name}_words.py")
