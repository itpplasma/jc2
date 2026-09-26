from sage.schemes.curves.zariski_vankampen import braid_monodromy, fundamental_group_from_braid_mon
R.<x,y> = QQ[]
eps = QQ(1) / 10^10
f = y^3 - x^4
g = y^4 - eps*(x-1)^5
for label, curve in [('34', f), ('45', g)]:
    bm = braid_monodromy(curve)[0]
    H = fundamental_group_from_braid_mon(bm, projective=False)
    print(label, 'braids', len(bm), 'group', H.simplified(), flush=True)
