# Evidence for Lemma F ((B) for a smooth partner) at the mu=11 R4 f=2 pair.
# D = {x^2=y^3}; D'_w a generic translate of a smooth curve through [1:0:0].
# Oracle: the pencil argument of proof.md s.2 (predicts G = B_3 x Z with the D'-letter central).
# Usage: sage zvk_smooth_partner.sage CASE PROJ   (CASE in graph2, graph3; PROJ in direct, oracle)
import sys
from sage.schemes.curves.zariski_vankampen import fundamental_group_arrangement
R.<x,y> = QQ[]
case, proj = sys.argv[1], sys.argv[2]
w1, w2 = QQ(1/5), QQ(2/7)
g1 = x^2 - y^3
if case == 'graph2':   # x = p(y), p = y^2 + y/3: type (1,2), end [1:0:0]
    Y = y - w2; g2 = x - w1 - (Y^2 + Y/3)
elif case == 'graph3': # x = y^3 + y: type (1,3), end [1:0:0]
    Y = y - w2; g2 = x - w1 - (Y^3 + Y)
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
