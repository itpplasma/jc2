from sage.all import *
import sage.schemes.curves.zariski_vankampen as zvk
R.<x,y> = QQ[]
a = 1
f = (y^2 - x^3) * (y^2 - x^3 + Rational(3,4)*a^2*x - Rational(1,4)*a^3)
print("poly:", f)
G = zvk.fundamental_group(f, projective=False)
print("gens:", G.gens())
print("rels:", G.relations())
print("num_gens", len(G.gens()), "num_rels", len(G.relations()))
