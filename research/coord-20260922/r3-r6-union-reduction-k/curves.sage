# Unions of k polynomial curves of one coprime weight type (r,s); census + triple points. Adapted from ../r1-r4-weighted-product/curves.sage.
# Leading weighted form y^r - kappa_j x^s with kappa_j = lc(q)^r / lc(p)^s; kappa_1 != kappa_2 below.
import sys
R.<x,y> = QQ[]
T.<t> = QQ[]
def implicit(p, q):
    S.<X,Y,tt> = QQ[]
    r = (p(tt) - X).resultant(q(tt) - Y, tt)
    f = R(r(x, y, 0)); return f / f.lc()
CONFIGS = {
 # k = 3, type (2,3), pairwise distinct kappa 1, 1/8, 1/27: A_2 cusp, nodal cubic, A_2 cusp (non-cone shapes)
 'u3':  [(t^2, t^3 + t^2), (2*t^2 - 1, t^3 + t^2 - t + 2), (3*t^2 + 1, t^3 + 2*t^2 - 1)],
 'u3b': [(t^2, t^3 + t^2), (2*t^2 - 1, t^3 - 2*t^2 - t - 1), (-3*t^2 + 2, t^3 + t^2 + 3)],
 'cA':  [(t^2, t^3 + t^2)],
 'nB':  [(2*t^2 - 1, t^3 + t^2 - t + 2)],
 'cC':  [(3*t^2 + 1, t^3 + 2*t^2 - 1)],
 'nB2': [(2*t^2 - 1, t^3 - 2*t^2 - t - 1)],
 'cC2': [(-3*t^2 + 2, t^3 + t^2 + 3)],
}
def setup(kind):
    cs = CONFIGS[kind]
    return [implicit(p, q) for p, q in cs], cs
def census(kind):
    fs, cs = setup(kind)
    for (p, q) in cs: print('type', (p.degree(), q.degree()), 'kappa', q.lc()^p.degree() / p.lc()^q.degree())
    F = prod(fs)
    I = R.ideal([F, F.derivative(x), F.derivative(y)])
    print('union sing scheme length', I.vector_space_dimension(), '#points', len(I.variety(QQbar)))
    for i in range(len(fs)):
        fi = fs[i]; Ii = R.ideal([fi, fi.derivative(x), fi.derivative(y)])
        print('comp', i, 'self-sing length', Ii.vector_space_dimension(), '#pts', len(Ii.variety(QQbar)),
              'deg', fi.degree(), 'y-deg', fi.degree(y))
        for j in range(i+1, len(fs)):
            J = R.ideal([fi, fs[j]])
            print('pair', i, j, 'intersection length', J.vector_space_dimension(), '#pts', len(J.variety(QQbar)),
                  '| mutual pts meeting self-sing of i or j:', R.ideal(list(J.gens()) + [fi.derivative(x), fi.derivative(y)]).dimension() >= 0,
                  R.ideal(list(J.gens()) + [fs[j].derivative(x), fs[j].derivative(y)]).dimension() >= 0)
if len(sys.argv) > 1 and sys.argv[1] in CONFIGS and 'curves' in sys.argv[0]:
    census(sys.argv[1])
def triple(kind):   # points on three components
    fs, cs = setup(kind)
    I = R.ideal(fs); print('triple-point ideal dim', I.dimension(), '(-1 = none)')
if len(sys.argv) > 1 and sys.argv[1] in CONFIGS and 'curves' in sys.argv[0] and len(setup(sys.argv[1])[0]) > 2:
    triple(sys.argv[1])
