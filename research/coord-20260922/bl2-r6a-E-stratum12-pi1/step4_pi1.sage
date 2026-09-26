import time
t0=time.time()
Rxy.<x,y> = QQ[]
F = x^6 - 24*x^5 - 2*x^3*y^2 + 168*x^4 - 24*x^3*y + 24*x^2*y^2 + y^4 - 624*x^3 - 288*x^2*y - 24*x*y^2 + 24*y^3 + 912*x^2 + 2208*x*y - 672*y^2 - 11904*x + 3968*y

# Engine A: vertical (y) projection, monic in y already
from sage.schemes.curves.zariski_vankampen import fundamental_group
G1 = fundamental_group(F, projective=False)
print("Engine A (vertical projection) presentation:", G1)
print("ngens A:", len(G1.gens()), "nrels A:", len(G1.relations()))
print("time so far:", time.time()-t0)
