# Braid monodromy with local meridian words at every critical fibre.
# usage: sage certified.sage c; projection X=x+c*y
import sys
from sage.schemes.curves.zariski_vankampen import braid_monodromy, conjugate_positive_form
D = 4; c = QQ(sys.argv[1])
K = QQ
e0 = 0
R.<X,Y> = K[]
x = X - c*Y; y = Y
f1 = y^2 - x*(x+1)^2
f2 = y^2 - (x+4/3)*(x+1/3)^2
bm, dic, dv, d = braid_monodromy(f1*f2, (f1, f2))
print("order-four point; c =", c, " strands d =", d, " vertical", dv)
print("strand->curve:", [dic[j] for j in range(d)])
F = FreeGroup(d)
rels = []
out = []
for k, b in enumerate(bm):
    cpf = conjugate_positive_form(b)
    for a, gl in cpf:
        g = prod(gl) if gl else b.parent().one()
        T = a.Tietze(); S = sorted(set(T)); m = len(S) + 1
        strands = list(range(min(S), min(S) + m))   # 1-indexed strands
        u = [F.gen(j-1) * g.inverse() for j in strands]
        curves = [dic[abs(w.Tietze()[len(w.Tietze())//2])-1] for w in u]
        out.append((k, T, curves, [w.Tietze() for w in u]))
        print("fibre", k, "alpha", T, "curves", curves, "u", [w.Tietze() for w in u])
    for xg in F.gens():
        rels.append((xg * b / xg).Tietze())
# GAP output
with open("certified_c%s.g" % str(c).replace('/', 'd'), "w") as fo:
    fo.write("F := FreeGroup(%d);\n" % d)
    fo.write("rels := %s;\n" % str([list(t) for t in rels]))
    fo.write("curve := %s;\n" % str([dic[j] for j in range(d)]))
    fo.write("loc := %s;\n" % str([[k, list(T), cv, [list(w) for w in u]] for (k, T, cv, u) in out]))
