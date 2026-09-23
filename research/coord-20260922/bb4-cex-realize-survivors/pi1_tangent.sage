# Affine complement group of the tangent pair (tangent_config.py), via Zariski-van Kampen (sirocco),
# with meridian-to-component map; saved as a GAP presentation for the oracle.
from sage.schemes.curves.zariski_vankampen import fundamental_group_arrangement
R.<x,y> = QQ[]
f1 = x^3 - y^2
f2 = -x^2 - 5*x*y/3 + 5*x/3 + y^3 - 25*y^2/36 + 25*y/18 - 25/36
G, dic = fundamental_group_arrangement([f1, f2], projective=False)
print(G)
print(dic)
with open('pi1_tangent.gap','w') as fh:
    n = G.ngens()
    fh.write('F:=FreeGroup(%d);; g:=GeneratorsOfGroup(F);;\n' % n)
    rels = []
    for r in G.relations():
        w = r.Tietze()
        rels.append('*'.join(('g[%d]' % a) if a>0 else ('g[%d]^-1' % (-a)) for a in w))
    fh.write('rels:=[%s];;\nG:=F/rels;;\n' % ',\n'.join(rels))
    fh.write('comp:=[%s];;\n' % ','.join('[%s]' % ','.join(str(abs(v.Tietze()[0]) if hasattr(v,'Tietze') else v) for v in dic[i]) for i in range(2)))
