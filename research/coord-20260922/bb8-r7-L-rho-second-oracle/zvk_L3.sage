from sage.all import *
import sage.schemes.curves.zariski_vankampen as zvk
R.<x,y> = QQ[]
a = 1
f1 = y^2 - x^3
f2 = y^2 - x^3 + Rational(3,4)*a^2*x - Rational(1,4)*a^3
f = f1*f2
bm, dic, dv, n = zvk.braid_monodromy(f, arrangement=(f1,f2))
print("n strands:", n)
print("dic (strand->component index):", dic)
print("num braids:", len(bm))
G = zvk.fundamental_group(f, simplified=False, puiseux=True, projective=False)
print("gens:", G.gens())
print("num rels:", len(G.relations()))
for r in G.relations():
    print(" rel:", r)
Gs = zvk.fundamental_group(f, simplified=True, puiseux=True, projective=False)
print("simplified gens:", Gs.gens())
for r in Gs.relations():
    print(" srel:", r)
