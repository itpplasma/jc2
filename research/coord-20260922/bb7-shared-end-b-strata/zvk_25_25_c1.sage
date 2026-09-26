import sys
from sage.schemes.curves.zariski_vankampen import fundamental_group_arrangement
R.<x,y> = QQ[]
def cyc(w):
    n = len(w); return set(tuple(w[i:]+w[:i]) for i in range(n))
def has_rel(rels, w):
    target = cyc(w) | cyc([-a for a in reversed(w)])
    return any(tuple(r) in target for r in rels)
def curves(al, b, c, e2, c1, e0):
    f1 = y^2 - x*(x^2+al)^2
    f2 = (y - e2*(x-b) - e0)^2 - (x-b)*(c*(x-b)^2+c1)^2
    return f1, f2
def run(tag, f1, f2):
    res = f1.resultant(f2, y).univariate_polynomial()
    sqf = res.gcd(res.derivative()).degree() == 0
    G, dic = fundamental_group_arrangement([f1, f2], projective=False, puiseux=False)
    rels = [list(r.Tietze()) for r in G.relations()]
    c1g = sorted({abs(v.Tietze()[0]) for v in dic[0] if len(v.Tietze()) == 1})
    c2g = sorted({abs(v.Tietze()[0]) for v in dic[1] if len(v.Tietze()) == 1})
    ok = set(c1g).isdisjoint(c2g) and set(c1g) | set(c2g) == set(range(1, G.ngens() + 1))
    allc = ok and all(has_rel(rels, [a, bb, -a, -bb]) for a in c1g for bb in c2g)
    print(tag, 'L', res.degree(), 'sqf', sqf, 'gens', G.ngens(), 'letter-partition', ok, 'literal-cross', allc)
    if not allc: print('  rels', rels)
    sys.stdout.flush()
which = sys.argv[1] if len(sys.argv) > 1 else 'direct'
f1, f2 = curves(0, QQ(3/11), QQ(1), QQ(1/3), QQ(1/5), QQ(2/7))
if which == 'oracle':
    sub = {x: x + 3*y/11, y: y + 2*x/13}
    f1, f2 = R(f1.subs(sub)), R(f2.subs(sub))
run('c=1(II-analog) A4cusp %s' % which, f1, f2)
