R.<t> = QQ[]
S.<x,y> = QQ[]
p = (1*t*(t+1)*(t-2)).integral() + 0
q = (1*t*(t+1)*(t-2)*(t-Rational(3)/2)).integral() + 0
T.<tt,xx,yy> = QQ[]
f = (p(tt)-xx).resultant(q(tt)-yy, tt)
f = S(str(f).replace('xx','x').replace('yy','y'))
import time
for sh in (0,2):
    t0=time.time()
    g = f(x+sh*y,y)
    C = Curve(g)
    G = C.fundamental_group()
    Gs = G.simplified()
    ab = Gs.abelian_invariants()
    print('shear',sh,'deg',g.degree(),'gens',Gs.ngens(),'rels',len(Gs.relations()),
          'abelian_inv',ab,'is_abelian', Gs.is_abelian() if Gs.ngens()<=4 else 'skip',
          'time', time.time()-t0, flush=True)
