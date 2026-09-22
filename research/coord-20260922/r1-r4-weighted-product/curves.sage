# Pairs of polynomial curves Gamma_j = (p_j(t), q_j(t)) of one coprime weight type (r,s) = (deg p, deg q).
# Leading weighted form y^r - kappa_j x^s with kappa_j = lc(q)^r / lc(p)^s; kappa_1 != kappa_2 below.
import sys
R.<x,y> = QQ[]
T.<t> = QQ[]
def implicit(p, q):
    S.<X,Y,tt> = QQ[]
    r = (p(tt) - X).resultant(q(tt) - Y, tt)
    f = R(r(x, y, 0)); return f / f.lc()
CONFIGS = {
 # (2,5): A_4-cusp curve (y-x^2)^2 = x^5 (kappa 1) + nodal (2,5) curve (odd part t(t^2-1)(t^2-2), kappa 1/32)
 'a4n':  [(t^2, t^5 + t^4), (2*t^2 - 1, t^5 - 3*t^3 + t^2 + 2*t + 3)],
 # (2,5): second nodal partner (odd part t(t^2-1)(t^2-3), kappa -1/27 after sign), independent coefficients
 'a4n2': [(t^2, t^5 + t^4), (-3*t^2 + 2, t^5 - 4*t^3 - 2*t^2 + 3*t - 1)],
 # (3,4): B4 curve (dual-of-graph, kappa 1) + a nodal (3,4) curve (kappa 1/16)
 'b4n':  [(t^3 - 3*t, t^4 - 2*t^2), (2*t^3 + t^2 - t + 1, t^4 + t^3 - 2*t + 3)],
 # (2,5): two A_4-cusp curves, kappa 1 and 1/32 (both factors nonabelian)
 'a4a4': [(t^2, t^5 + t^4), (2*t^2 + 1, t^5 + 3*t^4 - t^2 + 5)],
 'a4b':  [(2*t^2 + 1, t^5 + 3*t^4 - t^2 + 5)],
 # cone pairs K_1 u K_2' (Theorem R): y^r = x^s and the cone of kappa 2^-s with apex (1,0)
 'm23': [(t^2, t^3), (2*t^2 + 1, t^3)],
 'm25': [(t^2, t^5), (2*t^2 + 1, t^5)],
 'm34': [(t^3, t^4), (2*t^3 + 1, t^4)],
 'c23': [(t^2, t^3)], 'c25': [(t^2, t^5)], 'c34': [(t^3, t^4)],
 # single components (for the independently computed factor groups G_j)
 'a4':   [(t^2, t^5 + t^4)],
 'n25':  [(2*t^2 - 1, t^5 - 3*t^3 + t^2 + 2*t + 3)],
 'n25b': [(-3*t^2 + 2, t^5 - 4*t^3 - 2*t^2 + 3*t - 1)],
 'b4':   [(t^3 - 3*t, t^4 - 2*t^2)],
 'n34':  [(2*t^3 + t^2 - t + 1, t^4 + t^3 - 2*t + 3)],
 # control: parallel parabolas, same kappa (weight type (1,2))
 'par':  [(t, t^2), (t, t^2 + 1)],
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
