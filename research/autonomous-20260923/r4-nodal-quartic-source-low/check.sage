# Exact marked complement presentation for the nodal quartic sample.
# Usage: sage check.sage nodal24 direct|oracle
# The oracle projection is same-engine corroboration, not an independent oracle.
import sys
from sage.schemes.curves.zariski_vankampen import fundamental_group_arrangement
R.<x,y> = QQ[]
case, proj = sys.argv[1], sys.argv[2]
w1, w2 = QQ(1/5), QQ(2/7)
g1 = x^2 - y^3
Y=y-w2; X=x-w1
g2=(X-Y^2)^2-Y*(Y+1)^2
if proj == 'oracle':
    sub = {x: x + 3*y/11, y: y + 2*x/13}
    g1, g2 = g1.subs(sub), g2.subs(sub)
print(case, proj, 'resultant x-degree/squarefree:', end=' ')
r = g1.resultant(g2, y); print(r.degree(x), r.is_squarefree())
G, dic = fundamental_group_arrangement([g1, g2], projective=False)
print('G =', G); print('meridians', dic)
gens = G.gens()
def letters(k): return [str(w) for w in dic[k]]
A = [str(w) for w in dic[0]]; B = [str(w) for w in dic[1]]
# classify generators: letter i belongs to component k if the single-letter word x_i is a listed meridian of k
cls = {}
for k in (0,1):
    for w in dic[k]:
        t = w.Tietze()
        if len(t) == 1: cls.setdefault(abs(t[0]), set()).add(k)
n = len(gens)
partition = all(len(cls.get(i, set())) == 1 for i in range(1, n+1))
print('every generator is a single-letter meridian of exactly one component:', partition)
rels = [tuple(r.Tietze()) for r in G.relations()]
def cyc(t):
    out = set()
    for s in (t, tuple(-a for a in reversed(t))):
        for i in range(len(s)): out.add(s[i:] + s[:i])
    return out
relset = set().union(*[cyc(t) for t in rels]) if rels else set()
A = [i for i in cls if cls[i] == {0}]; B = [i for i in cls if cls[i] == {1}]
ok = partition and all(any(c in relset for c in [(a,b,-a,-b),(a,-b,-a,b),(-a,b,a,-b),(-a,-b,a,b)]) for a in A for b in B)
print('D-letters', A, 'Dprime-letters', B, 'literal-cross', ok)
