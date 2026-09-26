# W = Gamma_0 (cuspidal (2,3) curve, the singular-branch component, m = 2) u Gamma_1 (nodal (2,3) cubic, m_1 = 4).
# Each Gamma_j = (p_j(t), q_j(t)), deg p = 2, deg q = 3; kappa_j = lc(q)^2/lc(p)^3 distinct (NN holds).
import sys
R.<x,y> = QQ[]
T.<t> = QQ[]
def implicit(p, q):
    S.<X,Y,tt> = QQ[]
    r = (p(tt) - X).resultant(q(tt) - Y, tt)
    f = R(r(x, y, 0)); return f / f.lc()
CONFIGS = {
 'gen':  [(t^2, t^3), (-t^2 + 2, 2*t^3 + t^2 - 3*t + 1)],   # hand-picked; census: 8 points, length 9
 'gen2': [(t^2, t^3), (t^2 + 1, 3*t^3 - t^2 + 2*t - 2)],
}
def setup(kind):
    cs = CONFIGS[kind]
    return [implicit(p, q) for p, q in cs], cs
def census(kind):
    fs, cs = setup(kind)
    print('kappa', [q.lc()^2 / p.lc()^3 for p, q in cs])
    F = prod(fs); I = R.ideal([F, F.derivative(x), F.derivative(y)])
    print('sing scheme length', I.vector_space_dimension(), '#points', len(I.variety(QQbar)))
    J = R.ideal(fs); print('pair length', J.vector_space_dimension(), '#pts', len(J.variety(QQbar)))
    for i in range(2):
        fi = fs[i]; Ii = R.ideal([fi, fi.derivative(x), fi.derivative(y)])
        print('comp', i, 'self-sing length', Ii.vector_space_dimension(), 'pts', Ii.variety(QQbar))
if len(sys.argv) > 1 and sys.argv[1] in CONFIGS and 'curves' in sys.argv[0]:
    census(sys.argv[1])
