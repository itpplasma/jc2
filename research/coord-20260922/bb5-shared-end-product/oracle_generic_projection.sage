# Independent oracle: the A2/A4 translate sample of strata.sage, after the linear change x -> x + 3y/11, y -> y + 2x/13
# (projection center no longer the shared point, so ZvK uses 3+5 strands and a different braid monodromy).
from sage.schemes.curves.zariski_vankampen import fundamental_group_arrangement
R.<x,y> = QQ[]
f1 = x^3 - y^2
f2 = (x - 1/3)^5 - (y - 2/7 - (1/5)*(x - 1/3)^2)^2
X = x + 3*y/11; Y = y + 2*x/13
g1 = f1(X, Y); g2 = f2(X, Y)
print('degY', g1.degree(y), g2.degree(y), 'lc_y', g1.coefficient({y:3}), g2.coefficient({y:5}))
G, dic = fundamental_group_arrangement([g1, g2], projective=False)
print('ngens', G.ngens(), 'dic', dic)
with open('pi1_oracle.gap', 'w') as fh:
    fh.write('F:=FreeGroup(%d);; g:=GeneratorsOfGroup(F);;\n' % G.ngens())
    rels = ['*'.join(('g[%d]' % a) if a > 0 else ('g[%d]^-1' % (-a)) for a in r.Tietze()) for r in G.relations()]
    fh.write('rels:=[%s];;\nG:=F/rels;;\n' % ',\n'.join(rels))
    fh.write('comp:=[%s];;\n' % ','.join('[%s]' % ','.join(str(abs(v.Tietze()[0])) for v in dic[i]) for i in range(2)))
    fh.write('dicwords:=%s;;\n' % str([[list(v.Tietze()) for v in dic[i]] for i in range(2)]))
