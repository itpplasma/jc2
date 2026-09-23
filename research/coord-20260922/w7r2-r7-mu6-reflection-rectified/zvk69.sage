# Oracle A: Zariski-van Kampen (sirocco) presentation of pi_1(C^2 minus C_1), C_1 = {g(x,y^2)=0}.
R.<x,y> = QQ[]
def P(s): return s^3 - 2*s
g = lambda X, Yp: X - P(Yp - 4*X^3 + 4*X)
f = g(x, y^2)
from sage.schemes.curves.zariski_vankampen import fundamental_group
G = fundamental_group(f, projective=False)
print("ngens", G.ngens(), "nrels", len(G.relations()))
G2 = G.simplified(); print("simplified ngens", G2.ngens(), "nrels", len(G2.relations()))
import pickle
save([str(r) for r in G.relations()], "zvk69_rels")
print("abelianization", G.abelian_invariants())
with open("zvk69_pres.txt","w") as fh:
    fh.write(str(G.ngens())+"\n")
    for r in G.relations(): fh.write(str(r.Tietze())+"\n")
