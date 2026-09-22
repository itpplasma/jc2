R.<x,y,T> = QQ[]
X = T^6 + 2*T^2; Y = 2*T^9 + 6*T^5 + 3*T
f = (x - X).resultant(y - Y, T)
f = R(f)
fa = f.factor(); print(fa)
g = fa[0][0]
S.<x,y> = QQ[]
g = S(g.subs(T=0))
print(g.degree(), g.degree(y), g.degree(x))
from sage.schemes.curves.zariski_vankampen import fundamental_group
G = fundamental_group(g, projective=False)
print(G); print(G.simplified()); print("abelian?", G.abelian_invariants(), G.simplified().ngens())
