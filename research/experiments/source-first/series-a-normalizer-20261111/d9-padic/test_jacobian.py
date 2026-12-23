# Checks equations() against (III) and jacobian() against the symbolic Jacobian, for d = 1..5.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from charpoly_padic import equations, jacobian
from sage.all import PolynomialRing, QQ, matrix, ComplexField
for d in range(1, 6):
    R = PolynomialRing(QQ, ['u%d' % j for j in range(1, d + 1)] + ['k%d' % j for j in range(1, d + 1)] + ['r'])
    g = R.gens(); r = g[-1]
    u = [R(1)] + list(g[:d]); k = [R(1)] + list(g[d:2 * d])
    U = sum(u[j] * r**j for j in range(d + 1)); K = sum(k[j] * r**j for j in range(d + 1))
    lhs = 3 * (K**2 - K - r) - 2 * U * (r * U - r).derivative(r)
    ref = [lhs.coefficient({r: m}) for m in range(1, 2 * d + 1)]
    assert lhs.coefficient({r: 0}) == 0
    E = equations(u, k, d)
    assert all(a == b for a, b in zip(E, ref)), d
    Jsym = matrix([[e.derivative(v) for v in g[:2 * d]] for e in ref])
    import random
    pt = {v: QQ(random.randint(-9, 9)) / random.randint(1, 5) for v in g[:2 * d]}
    uu = [QQ(1)] + [pt[v] for v in g[:d]]; kk = [QQ(1)] + [pt[v] for v in g[d:2 * d]]
    assert jacobian(uu, kk, d, QQ) == Jsym.apply_map(lambda e: e.subs(pt)), d
print('equations and jacobian agree with (III) for d = 1..5')
