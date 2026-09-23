import time
from sage.schemes.curves.zariski_vankampen import fundamental_group
R = PolynomialRing(QQ, ['xx','yy'])
xx, yy = R.gens()
F = xx**5 - yy**6   # x=t^5, y=t^6 torus curve T(5,6): implicit eq x^5=y^6 up to unit
t0=time.time()
G = fundamental_group(F)
print('time', time.time()-t0)
print('gens', G.gens(), 'ngens', G.ngens(), 'nrels', len(G.relations()))
for r in G.relations():
    print(' rel', r)
print('abelian invariants', G.abelian_invariants())
gp = G.gap()
print(gp)
save(G,'fg_torus56.sobj')
