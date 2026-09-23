from sage.schemes.curves.zariski_vankampen import braid_monodromy, fundamental_group_from_braid_mon
R.<x,y,t> = QQ[]
X0,Y0 = t^3-3*t, t^4-3*t^2-2*t
f = R.ideal([x-X0, y-Y0]).elimination_ideal([t]).gens()[0]
S.<X,Y> = QQ[]
g = S(f.subs(x=X,y=Y))
print("curve:", g)
bm = braid_monodromy(g)
braids = bm[0]
print("number of singular fibres (braids):", len(braids))
for i,b in enumerate(braids):
    print(i, "exponent sum:", b.exponent_sum(), "braid:", b)
G = fundamental_group_from_braid_mon(braids, puiseux=False, simplified=True)
print("pi_1 presentation:", G)
print("abelian invariants:", G.abelian_invariants())
