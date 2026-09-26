# Three (2,3) polynomial curves Gamma_j = (p_j(t), q_j(t)), deg p=2, deg q=3, distinct kappa_j = lc(q)^2/lc(p)^3.
import sys
R.<x,y> = QQ[]
T.<t> = QQ[]
def implicit(p, q):
    S.<X,Y,tt> = QQ[]
    r = (p(tt) - X).resultant(q(tt) - Y, tt)
    f = R(r(x, y, 0)); return f / f.lc()
CONFIGS = {
 # generic: three nodal cubics
 'gen':  [(-t^2, 3*t^3 - 2*t^2 + t + 1), (-t^2 - 3, t^3 - t - 1), (t^2 - 1, t^3 + t^2 + 3*t)],  # found by pick.sage
 # Gamma_3 replaced by a cuspidal cubic (cyclic A_2 cusp option)
 # second generic representative (independent coefficients)
 'gen2': [(2*t^2 + 1, t^3 + 2*t^2 - t + 3), (t^2 - 2, 3*t^3 - t^2 + 2*t - 1), (-t^2 + 2, 2*t^3 + t + 2)],
 # degenerate: first trial triple; census shows a mutual tangency of Gamma_1, Gamma_3 (19 points, length 22)
 'deg1': [(t^2, t^3 - t), (t^2 + 1, 2*t^3 + t^2 - 3*t + 1), (2*t^2 - 1, t^3 - t^2 + 2*t - 2)],
 # degenerate: Gamma_3 tangent to Gamma_2 at (-4,-1) (Gamma_2 at t=1), Gamma_1, Gamma_2 as in 'gen'
 'tan23': [(-t^2, 3*t^3 - 2*t^2 + t + 1), (-t^2 - 3, t^3 - t - 1), (t^2 + t - 4, t^3 + 2*t^2 - t - 1)],
 'cusp': [(-t^2, 3*t^3 - 2*t^2 + t + 1), (-t^2 - 3, t^3 - t - 1), (t^2 - 1, t^3 + t^2)],
}
def setup(kind):
    cs = CONFIGS[kind]
    return [implicit(p, q) for p, q in cs], cs
def census(kind):
    fs, cs = setup(kind)
    for (p, q) in cs: print('kappa', q.lc()^2 / p.lc()^3)
    F = prod(fs)
    I = R.ideal([F, F.derivative(x), F.derivative(y)])
    print('sing scheme length', I.vector_space_dimension(), '#points', len(I.variety(QQbar)))
    for i in range(3):
        fi = fs[i]; Ii = R.ideal([fi, fi.derivative(x), fi.derivative(y)])
        print('comp', i, 'self-sing length', Ii.vector_space_dimension(), 'y-deg', fi.degree(y))
        for j in range(i+1, 3):
            J = R.ideal([fi, fs[j]])
            print('pair', i, j, 'length', J.vector_space_dimension(), '#pts', len(J.variety(QQbar)))
    K = R.ideal(fs)
    print('triple points', 0 if K.dimension() < 0 else len(K.variety(QQbar)))
if len(sys.argv) > 1 and sys.argv[1] in CONFIGS and 'curves' in sys.argv[0]:
    census(sys.argv[1])
