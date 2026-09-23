import time
from sage.schemes.curves.zariski_vankampen import fundamental_group
R.<t,x,y> = QQ[]
a = QQ(2); b = QQ(1)
f1 = (t^3+a*t^2) - x
f2 = (t^4+b*t^3) - y
Fxy = f1.resultant(f2, t)
PR.<xx,yy> = QQ[]
Fxy2 = PR(Fxy.subs({x:xx, y:yy}))
t0=time.time()
G = fundamental_group(Fxy2)
print('time:', time.time()-t0)
print('gens:', G.gens())
print('ngens:', G.ngens(), 'nrels:', len(G.relations()))
for r in G.relations():
    print(' rel:', r)
Gab = G.abelian_invariants()
print('abelianization invariants:', Gab)
# export to GAP for low-index subgroup search
fp = G.gap()
print(fp)
save(G, 'fg_P2.sobj')
