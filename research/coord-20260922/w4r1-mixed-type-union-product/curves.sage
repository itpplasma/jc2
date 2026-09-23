# w4r1: new configurations testing Thm G / Cor k predictions (not covered by URT).
#  k3  : graph (1,2) u (2,3) cusp-like kappa 1 u (2,3) kappa 1/8   -> predicted Z x G_2 x G_3
#  k3c : graph (1,2) u two A_2 cusps (2,3) kappa 1, 1/27 (from r3-r6 u3) -> predicted Z x T23 x T23
#  n24 : graph (1,2) u non-coprime (2,4) curve (t^2, t^4+t)        -> predicted Z x G_2
import sys
R.<x,y> = QQ[]
T.<t> = QQ[]
def implicit(p, q):
    S.<X,Y,tt> = QQ[]
    r = (p(tt) - X).resultant(q(tt) - Y, tt)
    f = R(r(x, y, 0)); return f / f.lc()
CONFIGS = {}
CONFIGS['k3'] = [(t, t^2 - t/2 + 1/3), (t^2 + t/2, t^3 - t^2 + 1), (2*t^2 - 1, t^3 + t - 2)]
CONFIGS['k3c'] = [(t, t^2 - t/2 + 1/3), (t^2, t^3 + t^2), (3*t^2 + 1, t^3 + 2*t^2 - 1)]
CONFIGS['n24'] = [(t, 2*t^2 + t - 1), (t^2, t^4 + t)]
for k in ('k3', 'k3c', 'n24'):
    for i, c in enumerate(CONFIGS[k]): CONFIGS['%s_c%d' % (k, i)] = [c]
def setup(kind):
    cs = CONFIGS[kind]
    return [implicit(p, q) for p, q in cs], cs
def census(kind):
    fs, cs = setup(kind)
    for i in range(len(fs)):
        fi = fs[i]; Ii = R.ideal([fi, fi.derivative(x), fi.derivative(y)])
        print('comp', i, 'deg', fi.degree(), 'self-sing pts', len(Ii.variety(QQbar)))
        for j in range(i+1, len(fs)):
            J = R.ideal([fi, fs[j]]); pts = J.variety(QQbar)
            Jx = fi.derivative(x)*fs[j].derivative(y) - fi.derivative(y)*fs[j].derivative(x)
            ntr = [pt for pt in pts if Jx(x=pt[x], y=pt[y]) == 0]
            sing = [pt for pt in pts if any(g.derivative(v)(x=pt[x], y=pt[y]) == 0 and g.derivative(w)(x=pt[x], y=pt[y]) == 0 for g in (fi, fs[j]) for v, w in [(x, y)])]
            print('pair', i, j, 'ideal dim', J.dimension(), '#pts', len(pts), 'len', J.vector_space_dimension(), 'nontransverse', len(ntr), 'on self-sing', len(sing))
    if len(fs) >= 3:
        print('triple ideal dim', R.ideal(fs[:3]).dimension())
if len(sys.argv) > 1 and 'curves' in sys.argv[0]:
    census(sys.argv[1])
