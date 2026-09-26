from sage.schemes.curves.zariski_vankampen import braid_monodromy, fundamental_group_from_braid_mon
R.<x,y,t> = QQ[]
X0 = t^3 - 3*t
a = QQ(4394)/1029; b = QQ(213)/49; c = QQ(0)
Y0 = t^4 + a*t^3 + b*t^2 + c*t
f = R.ideal([x-X0, y-Y0]).elimination_ideal([t]).gens()[0]
S.<X,Y> = QQ[]
g = S(f.subs(x=X,y=Y))
print("curve deg:", g.degree())
bm = braid_monodromy(g)
braids = bm[0]
print("n fibres:", len(braids))
for i,br in enumerate(braids):
    print(i, "exp sum:", br.exponent_sum())
G = fundamental_group_from_braid_mon(braids, puiseux=False, simplified=True)
print("pi_1:", G)
print("abelian inv:", G.abelian_invariants())
