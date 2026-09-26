# Braid monodromy with marked local meridian words at every critical fibre,
# nodal III* shared-end pair at a special E point. usage: sage bm.sage b e0 eps
# (adapted from r7-order4-pencil-ob-low/certified.sage; sirocco-certified)
import sys
from sage.schemes.curves.zariski_vankampen import braid_monodromy, conjugate_positive_form
mp = sys.argv[4] if len(sys.argv) > 4 else "t^2+1"; emb = CC(sage_eval(sys.argv[5])) if len(sys.argv) > 5 else CC(0,1)
TT.<t> = QQ[]
K.<i> = NumberField(sage_eval(mp, locals={"t": t}), embedding=emb)
b = K(sage_eval(sys.argv[1], locals={'I':i})); e0 = K(sage_eval(sys.argv[2], locals={'I':i}))
eps = K(sage_eval(sys.argv[3], locals={'I':i})); c1 = 1 + 3*b/2
R.<X,Y> = K[]
x = X - eps*Y; y = Y
f1 = y^2 - x*(x+1)^2
f2 = (y-e0)^2 - (x-b)*(x-b+c1)^2
bm, dic, dv, d = braid_monodromy(f1*f2, (f1, f2))
print("b,e0,eps =", b, e0, eps, " strands", d, " vertical", dv)
print("strand->curve:", [dic[j] for j in range(d)])
F = FreeGroup(d); rels = []; out = []
for k, br in enumerate(bm):
    for a, gl in conjugate_positive_form(br):
        g = prod(gl) if gl else br.parent().one()
        T = a.Tietze(); S = sorted(set(T)); m = len(S) + 1
        strands = list(range(min(S), min(S) + m))
        u = [F.gen(j-1) * g.inverse() for j in strands]
        curves = [dic[abs(w.Tietze()[len(w.Tietze())//2])-1] for w in u]
        out.append((k, T, curves, [w.Tietze() for w in u]))
        print("fibre", k, "alpha", T, "curves", curves, "u", [w.Tietze() for w in u])
    for xg in F.gens():
        rels.append((xg * br / xg).Tietze())
tag = "b%s_e%s_eps%s" % tuple(str(v).replace('/', 'd').replace('*','') for v in (b, e0, eps))
with open("bm_%s.g" % tag, "w") as fo:
    fo.write("F := FreeGroup(%d);\n" % d)
    fo.write("rels := %s;\n" % str([list(t) for t in rels]))
    fo.write("curve := %s;\n" % str([dic[j] for j in range(d)]))
    fo.write("loc := %s;\n" % str([[k, list(T), cv, [list(w) for w in u]] for (k, T, cv, u) in out]))
print("wrote bm_%s.g" % tag)
