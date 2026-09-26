import time
from sage.schemes.curves.zariski_vankampen import fundamental_group
d = 4
a = QQ(1)
b = QQ(4*6*1)/QQ(25)  # d(d+2)a/(d+1)^2
print('a,b=',a,b)
R = PolynomialRing(QQ, ['t','x','y'])
t,x,y = R.gens()
f1 = (t**d*(t+a)) - x
f2 = (t**(d+1)*(t+b)) - y
Fxy = f1.resultant(f2, t)
PR = PolynomialRing(QQ, ['xx','yy']); xx,yy = PR.gens()
Fxy2 = PR(Fxy.subs({x:xx,y:yy}))
print('degree', Fxy2.total_degree())
t0=time.time()
G = fundamental_group(Fxy2)
print('time', time.time()-t0)
print('gens', G.gens(), 'ngens', G.ngens(), 'nrels', len(G.relations()))
print('abelian invariants', G.abelian_invariants())
save(G, 'fg_graphdual_d4.sobj')
