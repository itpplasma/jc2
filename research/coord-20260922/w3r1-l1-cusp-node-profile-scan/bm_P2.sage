import time
from sage.schemes.curves.zariski_vankampen import braid_monodromy
R.<t,x,y> = QQ[]
a = QQ(2); b = QQ(1)
f1 = (t^3+a*t^2) - x
f2 = (t^4+b*t^3) - y
Fxy = f1.resultant(f2, t)
print('Fxy factors:', Fxy.factor())
PR.<xx,yy> = QQ[]
Fxy2 = PR(Fxy.subs({x:xx, y:yy}))
print('degree x,y:', Fxy2.degree(xx), Fxy2.degree(yy))
t0=time.time()
bm = braid_monodromy(Fxy2)
print('n_braids:', len(bm[0]), 'time:', time.time()-t0)
print('bm[0] braids:', [str(br) for br in bm[0]])
print('bm[1] strand->component:', bm[1])
print('bm[2]:', bm[2] if len(bm) > 2 else None)
print('bm[3]:', bm[3] if len(bm) > 3 else None)
print('n strands total:', bm[0][0].parent().strands() if bm[0] else None)
save(bm, 'bm_P2.sobj')
