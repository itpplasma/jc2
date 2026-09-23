import time
R.<x,y> = QQ[]
S.<t,X,Y> = QQ[]
def implicit(p, q):
    return R(S(p - X).resultant(S(q - Y), t).subs(X=x, Y=y))
for (name, p, q) in [('(4,6) t^6+t^5', t^4, t^6 + t^5), ('(4,6) t^6+t', t^4, t^6 + t)]:
    F = implicit(p, q); t0 = time.time()
    G = F.parent().ideal(F)  # dummy
    from sage.schemes.curves.zariski_vankampen import fundamental_group
    g = fundamental_group(F, projective=False)
    print(name, 'deg', F.degree(), 'rels', len(g.relations()), 'abelian?', g.is_abelian(), 'time %.1f' % (time.time()-t0))
    gg = g.gap(); print('  LowIndex counts', [len([H for H in libgap.LowIndexSubgroupsFpGroup(gg, k) if libgap.Index(gg, H) == k]) for k in range(1, 6)])
