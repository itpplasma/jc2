# (B) for generic translates of shared-end cubic pairs, one sample per stratum, two projections.
# C1 = (t^2, t^3+al*t): f1 = y^2 - x(x+al)^2 (al=0: A2 cusp, al!=0: A1 node).
# C2 = (s^2+b, c s^3+e2 s^2+c1 s+e0): f2 = (y-e2(x-b)-e0)^2 - (x-b)(c(x-b)+c1)^2.
# Strata of the generic translate: I c^2!=1 (L=6), II c=1,e2!=0 (L=5), III c=1,e2=0 (L=4).
import sys
from sage.schemes.curves.zariski_vankampen import fundamental_group_arrangement
R.<x,y> = QQ[]
def cyc(w):
    n = len(w); return set(tuple(w[i:]+w[:i]) for i in range(n))
def has_rel(rels, w):
    target = cyc(w) | cyc([-a for a in reversed(w)])
    return any(tuple(r) in target for r in rels)
def curves(al, b, c, e2, c1, e0):
    f1 = y^2 - x*(x+al)^2
    f2 = (y - e2*(x-b) - e0)^2 - (x-b)*(c*(x-b)+c1)^2
    return f1, f2
def run(tag, f1, f2):
    res = f1.resultant(f2, y).univariate_polynomial()
    sqf = res.gcd(res.derivative()).degree() == 0
    for g in (f1, f2):
        assert g.coefficient({y: g.degree(y)}).is_constant(), 'not y-monic'
    G, dic = fundamental_group_arrangement([f1, f2], projective=False, puiseux=False)
    rels = [list(r.Tietze()) for r in G.relations()]
    # letters that are single-letter meridians of component i; need a partition of all generators
    c1g = sorted({abs(v.Tietze()[0]) for v in dic[0] if len(v.Tietze()) == 1})
    c2g = sorted({abs(v.Tietze()[0]) for v in dic[1] if len(v.Tietze()) == 1})
    ok = set(c1g).isdisjoint(c2g) and set(c1g) | set(c2g) == set(range(1, G.ngens() + 1))
    allc = ok and all(has_rel(rels, [a, b_, -a, -b_]) for a in c1g for b_ in c2g)
    print(tag, 'L', res.degree(), 'sqf', sqf, 'gens', G.ngens(), 'letter-partition', ok,
          'C1', c1g, 'C2', c2g, 'literal-cross', allc)
    if not allc:
        print('   rels', rels, 'dic', {k: [v.Tietze() for v in dic[k]] for k in dic})
    sys.stdout.flush()
    return G, dic
strata = {'I': (2, QQ(1/3)), 'II': (1, QQ(1/3)), 'III': (1, 0)}
b, e0 = QQ(1/5), QQ(2/7)
if len(sys.argv) > 5: b, e0 = QQ(sys.argv[4]), QQ(sys.argv[5])
only_c1 = sys.argv[6] if len(sys.argv) > 6 else None
which = sys.argv[1] if len(sys.argv) > 1 else 'direct'
only = sys.argv[2] if len(sys.argv) > 2 else None
only_al = sys.argv[3] if len(sys.argv) > 3 else None
for sn, (c, e2) in strata.items():
    if only and sn != only: continue
    for aln, al in (('A2', 0), ('A1', 1)):
        if only_al and aln != only_al: continue
        for c1n, c1 in (('A2', 0), ('A1', -3)):
            if only_c1 and c1n != only_c1: continue
            if sn == 'III': assert 2*al + 3*b - 2*c1 != 0
            f1, f2 = curves(al, b, c, e2, c1, e0)
            if which == 'oracle':
                sub = {x: x + 3*y/11, y: y + 2*x/13}
                f1, f2 = f1.subs(sub), f2.subs(sub)
            run('%s %s/%s %s' % (sn, aln, c1n, which), f1, f2)
