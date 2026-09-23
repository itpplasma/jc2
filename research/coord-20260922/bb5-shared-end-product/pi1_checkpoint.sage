# Affine complement groups for shared-end pairs at [0:1:0] (Zariski-van Kampen, sirocco).
import sys
from sage.schemes.curves.zariski_vankampen import fundamental_group_arrangement
R.<x,y> = QQ[]
cases = {
 'cusp_origin': (x^3 - y^2, x^5 - y^2),                     # (2,3),(2,5); mutual pts: origin (both cusps), x=+-1
 'translate':   (x^3 - y^2, (x-1/3)^5 - (y-2/7)^2),         # (2,5) translated, still end [0:1:0]
}
name = sys.argv[1]
f1, f2 = cases[name]
print(name, 'affine mutual points (resultant in x):', factor(f1.resultant(f2, y)))
G, dic = fundamental_group_arrangement([f1, f2], projective=False)
Gs = G.simplified()
print('ngens', G.ngens(), 'nrels', len(G.relations()))
print('abelian invariants', G.abelian_invariants())
print('meridian dic', dic)
with open('pi1_%s.gap' % name, 'w') as fh:
    n = G.ngens()
    fh.write('F:=FreeGroup(%d);; g:=GeneratorsOfGroup(F);;\n' % n)
    rels = []
    for r in G.relations():
        w = r.Tietze()
        rels.append('*'.join(('g[%d]' % a) if a > 0 else ('g[%d]^-1' % (-a)) for a in w))
    fh.write('rels:=[%s];;\nG:=F/rels;;\n' % ',\n'.join(rels))
    fh.write('comp:=[%s];;\n' % ','.join('[%s]' % ','.join(str(abs(v.Tietze()[0])) for v in dic[i]) for i in range(2)))
