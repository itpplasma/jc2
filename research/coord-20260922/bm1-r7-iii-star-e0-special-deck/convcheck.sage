# V1: convention check. For every fibre braid b = gamma*alpha*gamma^-1 (conjugate_positive_form),
# verify x*b == ((x*gamma)*alpha)*gamma^-1 in the free group (right Artin action), so the ZvK relations
# {x*b = x} have the same normal closure as the local-model relations R_alpha(u), u_j = x_j*gamma^-1.
import sys
from sage.schemes.curves.zariski_vankampen import braid_monodromy, conjugate_positive_form
D = ZZ(sys.argv[1]); c = QQ(sys.argv[2])
P.<z> = QQ[]
K.<r> = NumberField(z^2 - D, embedding=CC(0, sqrt(-D)))
e0 = r/9
R.<X,Y> = K[]
x = X - c*Y; y = Y
f1 = y^2 - x*(x+1)^2; f2 = (y-e0)^2 - (x+2/3)^3
bm, dic, dv, d = braid_monodromy(f1*f2, (f1, f2))
F = FreeGroup(d); ok = True
for k, b in enumerate(bm):
    cpf = conjugate_positive_form(b)
    assert len(cpf) == 1
    a, gl = cpf[0]
    g = prod(gl) if gl else b.parent().one()
    assert b == g * a * g.inverse()
    for xg in F.gens():
        ok = ok and (xg * b == ((xg * g) * a) * g.inverse())
    # local model relations in the standard generators
    T = a.Tietze(); S = sorted(set(T)); st = list(range(min(S), min(S)+len(S)+1))
    print("fibre", k, "alpha", T, "local model: x_j*alpha for j in", st, ":", [(F.gen(j-1)*a) for j in st])
print("right-action identity x*b == ((x*gamma)*alpha)*gamma^-1 for all fibres and generators:", ok)
