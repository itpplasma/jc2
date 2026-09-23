# Direct (projection from the shared point) presentation of the strata.sage A2/A4 sample, with meridian words.
from sage.schemes.curves.zariski_vankampen import fundamental_group_arrangement
R.<x,y> = QQ[]
f1 = x^3 - y^2
f2 = (x - 1/3)^5 - (y - 2/7 - (1/5)*(x - 1/3)^2)^2
G, dic = fundamental_group_arrangement([f1, f2], projective=False)
print('ngens', G.ngens(), 'dic', dic)
with open('pi1_direct.gap', 'w') as fh:
    fh.write('F:=FreeGroup(%d);; g:=GeneratorsOfGroup(F);;\n' % G.ngens())
    rels = ['*'.join(('g[%d]' % a) if a > 0 else ('g[%d]^-1' % (-a)) for a in r.Tietze()) for r in G.relations()]
    fh.write('rels:=[%s];;\nG:=F/rels;;\n' % ',\n'.join(rels))
    fh.write('dicwords:=%s;;\n' % str([[list(v.Tietze()) for v in dic[i]] for i in range(2)]))
