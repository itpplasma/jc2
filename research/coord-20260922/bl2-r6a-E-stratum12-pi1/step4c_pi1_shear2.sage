import time
t0=time.time()
Rxy.<x,y> = QQ[]
F = x^6 - 24*x^5 - 2*x^3*y^2 + 168*x^4 - 24*x^3*y + 24*x^2*y^2 + y^4 - 624*x^3 - 288*x^2*y - 24*x*y^2 + 24*y^3 + 912*x^2 + 2208*x*y - 672*y^2 - 11904*x + 3968*y

c = QQ(3)/QQ(2)
Fsh = F.subs(y = y + c*x)
print("sheared(y->y+3x/2) deg_y:", Fsh.degree(y), "deg_x:", Fsh.degree(x))
Fy = Fsh.polynomial(y)
print("lc_y:", Fy.leading_coefficient())
from sage.schemes.curves.zariski_vankampen import fundamental_group
G2 = fundamental_group(Fsh, projective=False)
print("Engine B (shear y->y+3x/2) presentation:", G2)
print("ngens B:", len(G2.gens()), "nrels B:", len(G2.relations()))
print("time:", time.time()-t0)
