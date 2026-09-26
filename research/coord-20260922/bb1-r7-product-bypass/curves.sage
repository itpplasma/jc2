# bb1 (w11): nonabelian mixed-type pair sharing the point at infinity [0:1:0].
# G1 = (t^2, t^3): type (2,3), A_2 cusp at 0 (group T(2,3)).
# G2 = (t^2+A, t^5+B t^2+C): type (2,5), A_4 cusp at (A,C) (group T(2,5)).
import sys
R.<x,y> = QQ[]
T.<t> = QQ[]
def implicit(p, q):
    S.<X,Y,tt> = QQ[]
    r = (p(tt) - X).resultant(q(tt) - Y, tt)
    f = R(r(x, y, 0)); return f / f.lc()
CONFIGS = {}
def add(name, cs):
    CONFIGS[name] = cs
    for i, c in enumerate(cs): CONFIGS['%s_c%d' % (name, i)] = [c]
add('m2325a', [(t^2, t^3), (t^2 + 1, t^5 + t^2/3 + 2)])
add('m2325b', [(t^2 + t/2, t^3 - t), (t^2 - 2, t^5 + t^2 - 1/2)])
def setup(kind):
    cs = CONFIGS[kind]
    return [implicit(p, q) for p, q in cs], cs
def census(kind):
    fs, cs = setup(kind)
    for i in range(len(fs)):
        fi = fs[i]; Ii = R.ideal([fi, fi.derivative(x), fi.derivative(y)])
        sing = Ii.variety(QQbar)
        print('comp', i, 'deg', fi.degree(), 'y-deg', fi.degree(y), 'self-sing pts', len(sing))
        for j in range(i+1, len(fs)):
            J = R.ideal([fi, fs[j]]); pts = J.variety(QQbar)
            Jx = fi.derivative(x)*fs[j].derivative(y) - fi.derivative(y)*fs[j].derivative(x)
            nontr = [pt for pt in pts if Jx(x=pt[x], y=pt[y]) == 0]
            print('pair', i, j, 'dim', J.dimension(), 'vector-space dim', J.vector_space_dimension() if J.dimension()==0 else None,
                  '#pts', len(pts), 'nontransverse', len(nontr))
if len(sys.argv) > 1 and sys.argv[1] in CONFIGS and 'curves' in sys.argv[0]:
    census(sys.argv[1])
