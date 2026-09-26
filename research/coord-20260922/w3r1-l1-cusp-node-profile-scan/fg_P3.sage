import time
from sage.schemes.curves.zariski_vankampen import fundamental_group
def run(av, bv, shift=0, label=''):
    R.<t,x,y> = QQ[]
    a = QQ(av); b = QQ(bv)
    f1 = (t^4+a*t^3) - x
    f2 = (t^5+b*t^4) - y
    Fxy = f1.resultant(f2, t)
    PR.<xx,yy> = QQ[]
    Fxy2 = PR(Fxy.subs({x:xx, y:yy}))
    if shift != 0:
        Fxy2 = Fxy2.subs({xx: xx + shift*yy})
    print(label, 'degree x,y:', Fxy2.degree(xx), Fxy2.degree(yy))
    t0=time.time()
    G = fundamental_group(Fxy2, simplified=False)
    print(label, 'ngens raw:', G.ngens(), 'nrels raw:', len(G.relations()), 'time:', time.time()-t0)
    Gs = G.simplified()
    print(label, 'ngens simplified:', Gs.ngens(), 'rels:', [str(r) for r in Gs.relations()])
    print(label, 'abelian invariants:', Gs.abelian_invariants())

run(2,1,0,'P3_seedA')
run(3,-2,0,'P3_seedB')
