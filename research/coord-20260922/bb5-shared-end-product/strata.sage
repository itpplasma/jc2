# Checkpoint family: C1=(t^2, t^3+al*t) [A2 if al=0, A1 node else], C2=(s^2+b1, s^5+c3 s^3+c1 s+e4 s^4+b2)
# with shared end [0:1:0]; own-singularity strata of C2: 2A1, A1+A2 (c1=0), A3 (c3^2=4c1), A4 (c1=c3=0).
# For each stratum pair, a translate with transverse affine mutual points; test whether every
# C1-generator commutes with every C2-generator as a literal relator (cyclic word / inverse).
import sys
from sage.schemes.curves.zariski_vankampen import fundamental_group_arrangement
R.<x,y> = QQ[]
S.<t> = QQ[]
def implicit(px, py):
    T.<tt,X,Y> = QQ[]
    I = T.ideal([X - px(tt), Y - py(tt)])
    g = I.elimination_ideal(tt).gens()[0]
    return R(g.subs(tt=0)(0, x, y)) if False else R(str(g).replace('X','x').replace('Y','y'))
def cyc(w):
    n = len(w); return set(tuple(w[i:]+w[:i]) for i in range(n))
def has_rel(rels, w):
    target = cyc(w) | cyc([-a for a in reversed(w)])
    return any(tuple(r) in target for r in rels)
C1s = {'A2': t^3, 'A1': t^3 - t}
C2s = {'A4': t^5, 'A1A2': t^5 - t^3, 'A3': t^5 - 2*t^3 + t, '2A1': t^5 - 5*t^3 + 4*t}
b1, b2, e4 = QQ(1/3), QQ(2/7), QQ(1/5)
for n1, q1 in C1s.items():
    for n2, q2 in C2s.items():
        f1 = implicit(lambda s: s^2, lambda s: q1(s))
        f2 = implicit(lambda s: s^2 + b1, lambda s: q2(s) + e4*s^4 + b2)
        res = f1.resultant(f2, y).univariate_polynomial()
        sqf = (res.gcd(res.derivative()).degree() == 0)
        G, dic = fundamental_group_arrangement([f1, f2], projective=False)
        rels = [list(r.Tietze()) for r in G.relations()]
        assert all(len(v.Tietze()) == 1 for i in (0, 1) for v in dic[i]), dic
        assert set(dic.keys()) == {0, 1} and G.ngens() == len(dic[0]) + len(dic[1])
        c1 = [abs(v.Tietze()[0]) for v in dic[0]]; c2 = [abs(v.Tietze()[0]) for v in dic[1]]
        allc = all(has_rel(rels, [a, b, -a, -b]) for a in c1 for b in c2)
        print(n1, n2, 'deg f', f1.degree(), f2.degree(), 'mutual deg', res.degree(), 'squarefree', sqf,
              'gens', G.ngens(), 'C1', c1, 'C2', c2, 'cross-commutators literal:', allc)
        sys.stdout.flush()
