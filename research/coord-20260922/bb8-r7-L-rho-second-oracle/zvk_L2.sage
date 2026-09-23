from sage.all import *
import sage.schemes.curves.zariski_vankampen as zvk
R.<x,y> = QQ[]
a = 1
f1 = y^2 - x^3
f2 = y^2 - x^3 + Rational(3,4)*a^2*x - Rational(1,4)*a^3
f = f1*f2
print("== braid monodromy meridians per factor (bm) ==")
bm, dic, fdic, dist = zvk.braid_monodromy(f, return_data=True)
print("dic (factor of poly assigned to each strand?)", dic)
print("fdic", fdic)
G = zvk.fundamental_group_from_braid_mon(bm, degree=None, simplified=False)
print("UNsimplified gens:", G.gens())
print("UNsimplified rels count:", len(G.relations()))
for r in G.relations():
    print(" rel:", r)
