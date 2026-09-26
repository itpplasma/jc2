import time, sys
from sage.schemes.curves.zariski_vankampen import fundamental_group
R.<x,y> = QQ[]
S.<t,X,Y> = QQ[]
def implicit(p, q):
    return R(S(p - X).resultant(S(q - Y), t).subs(X=x, Y=y))
cands = [('t^4, t^6+t^3+t', t^4, t^6+t^3+t), ('t^4+t^2, t^6+t', t^4+t^2, t^6+t),
         ('t^4+t^3, t^6', t^4+t^3, t^6), ('t^4-2t^2, t^6+t^3', t^4-2*t^2, t^6+t^3),
         ('t^4+t^3, t^6+t^2', t^4+t^3, t^6+t^2)]
T0 = time.time()
for (name, p, q) in cands:
    if time.time() - T0 > 90: break
    F = implicit(p, q); t0 = time.time()
    if F.degree(y) != 4: print(name, 'not birational/degree', F.degree(y)); continue
    g = fundamental_group(F, projective=False)
    print(name, 'deg', F.degree(), 'ngens', len(g.gens()), 'abelian?', g.is_abelian(), 'time %.1f' % (time.time()-t0)); sys.stdout.flush()
