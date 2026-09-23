import time
from sage.schemes.curves.zariski_vankampen import fundamental_group
R.<t,x,y> = QQ[]
f1 = (t^3-3*t) - x
f2 = (t^4-2*t^2) - y
Fxy = f1.resultant(f2, t)
PR.<xx,yy> = QQ[]
Fxy2 = PR(Fxy.subs({x:xx, y:yy}))
print('B4 degree x,y:', Fxy2.degree(xx), Fxy2.degree(yy))
t0=time.time()
G = fundamental_group(Fxy2, simplified=False)
print('B4 ngens raw:', G.ngens(), 'nrels raw:', len(G.relations()), 'time:', time.time()-t0)
Gs = G.simplified()
print('B4 ngens simplified:', Gs.ngens())
print('B4 rels:', [str(r) for r in Gs.relations()])
print('B4 abelian invariants:', Gs.abelian_invariants())
