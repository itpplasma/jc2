import time
t0=time.time()
Rxy.<x,y> = QQ[]
F = x^6 - 24*x^5 - 2*x^3*y^2 + 168*x^4 - 24*x^3*y + 24*x^2*y^2 + y^4 - 624*x^3 - 288*x^2*y - 24*x*y^2 + 24*y^3 + 912*x^2 + 2208*x*y - 672*y^2 - 11904*x + 3968*y

# Engine B: generic shear x -> x + c*y (or y -> y + c*x), c a "random" rational,
# to change the projection direction away from the original vertical one
c = QQ(7)/QQ(3)
Fsh = F.subs(x = x + c*y)
print("sheared F degree in y:", Fsh.degree(y), "in x:", Fsh.degree(x))
from sage.schemes.curves.zariski_vankampen import fundamental_group
G2 = fundamental_group(Fsh, projective=False)
print("Engine B (sheared projection, c=7/3) presentation:", G2)
print("ngens B:", len(G2.gens()), "nrels B:", len(G2.relations()))
print("time:", time.time()-t0)
