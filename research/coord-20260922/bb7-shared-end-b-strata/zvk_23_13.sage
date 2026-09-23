# (B) for shared-end pairs: C1 type (2,3), C2 type (1,3), sharing the point at infinity.
# C1 = (t^2, t^3+al*t): f1 = y^2 - x(x+al)^2   (al=0: A2 cusp, al!=0: A1 node)
# C2 = (s, s^3+p*s+q0), translated by b in x: f2 = y - (c*(x-b)^3 + p*(x-b) + q0), c!=0 fixed (its own leading "kappa"; c^2 is the resultant's
# leading coefficient and NEVER vanishes, so there is a single generic stratum for the pair topology, independent of c,p,q0,b -- unlike the (2,3)/(2,3) case).
import sys
from sage.schemes.curves.zariski_vankampen import fundamental_group_arrangement
R.<x,y> = QQ[]
def cyc(w):
    n = len(w); return set(tuple(w[i:]+w[:i]) for i in range(n))
def has_rel(rels, w):
    target = cyc(w) | cyc([-a for a in reversed(w)])
    return any(tuple(r) in target for r in rels)
def curves(al, c, b, p, q0):
    f1 = y^2 - x*(x+al)^2
    f2 = y - (c*(x-b)^3 + p*(x-b) + q0)
    return f1, f2
def run(tag, f1, f2):
    res = f1.resultant(f2, y).univariate_polynomial()
    sqf = res.gcd(res.derivative()).degree() == 0
    assert f1.coefficient({y: f1.degree(y)}).is_constant(), 'f1 not y-monic'
    G, dic = fundamental_group_arrangement([f1, f2], projective=False, puiseux=False)
    rels = [list(r.Tietze()) for r in G.relations()]
    c1g = sorted({abs(v.Tietze()[0]) for v in dic[0] if len(v.Tietze()) == 1})
    c2g = sorted({abs(v.Tietze()[0]) for v in dic[1] if len(v.Tietze()) == 1})
    ok = set(c1g).isdisjoint(c2g) and set(c1g) | set(c2g) == set(range(1, G.ngens() + 1))
    allc = ok and all(has_rel(rels, [a, bb, -a, -bb]) for a in c1g for bb in c2g)
    print(tag, 'L', res.degree(), 'sqf', sqf, 'gens', G.ngens(), 'letter-partition', ok,
          'C1', c1g, 'C2', c2g, 'literal-cross', allc)
    if not allc:
        print('   rels', rels, 'dic', {k: [v.Tietze() for v in dic[k]] for k in dic})
    sys.stdout.flush()
    return G, dic

which = sys.argv[1] if len(sys.argv) > 1 else 'direct'
only_al = sys.argv[2] if len(sys.argv) > 2 else None
c, p, q0 = QQ(-2), QQ(-3/7), QQ(5/9)
b = QQ(-4/13)
for aln, al in (('A2', 0), ('A1', 1)):
    if only_al and aln != only_al: continue
    f1, f2 = curves(al, c, b, p, q0)
    if which == 'oracle':
        sub = {x: x + 3*y/11, y: y + 2*x/13}
        f1, f2 = f1.subs(sub), f2.subs(sub)
        f1 = R(f1); f2 = R(f2)
    run('%s %s' % (aln, which), f1, f2)
