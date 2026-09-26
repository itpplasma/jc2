# Probe (B) beyond the checkpoint: generic translates of cuspidal (a,b)-curves sharing [0:1:0], unequal a/b.
from sage.schemes.curves.zariski_vankampen import fundamental_group_arrangement
R.<x,y> = QQ[]
def cyc(w):
    n = len(w); return set(tuple(w[i:]+w[:i]) for i in range(n))
def has_rel(rels, w):
    target = cyc(w) | cyc([-a for a in reversed(w)])
    return any(tuple(r) in target for r in rels)
pairs = {'(2,3)/(3,4)': (x^3 - y^2, (x-1/3)^4 - (y-2/7)^3), '(2,3)/(3,5)': (x^3 - y^2, (x-1/3)^5 - (y-2/7)^3)}
for name, (f1, f2) in pairs.items():
    res = f1.resultant(f2, y).univariate_polynomial()
    G, dic = fundamental_group_arrangement([f1, f2], projective=False)
    single = all(len(v.Tietze()) == 1 for i in (0, 1) for v in dic[i]) and G.ngens() == len(dic[0]) + len(dic[1])
    rels = [list(r.Tietze()) for r in G.relations()]
    c1 = [abs(v.Tietze()[0]) for v in dic[0]]; c2 = [abs(v.Tietze()[0]) for v in dic[1]]
    print(name, 'mutual deg', res.degree(), 'squarefree', res.gcd(res.derivative()).degree() == 0, 'gens', G.ngens(),
          'single-gen meridians', single, 'cross-commutators literal:', all(has_rel(rels, [a, b, -a, -b]) for a in c1 for b in c2))
