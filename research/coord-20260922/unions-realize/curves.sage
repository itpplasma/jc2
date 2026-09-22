# Curve setup: Gamma_2 = E6 curve (t^3,t^4); Gamma_1 = shifted/scaled (3,4) curve.
import sys
R.<x,y> = QQ[]
T.<t> = QQ[]
def implicit(p, q):
    S.<X,Y,tt> = QQ[]
    r = (p(tt) - X).resultant(q(tt) - Y, tt)
    return R(r.subs(X=x, Y=y) if False else r(x, y, 0))
def setup(kind):
    f2 = y^3 - x^4
    if kind == 'twocusp':
        p1 = t^3 - 3*t + 1; q1 = 2*(t^4 - 2*t^2) + 5
    elif kind == 'e6':
        p1 = t^3 + 2; q1 = 2*t^4 + 1
    f1 = implicit(p1, q1)
    f1 = f1 / f1.lc() if f1.lc() != 0 else f1
    return f1, f2, p1, q1
if len(sys.argv)>1 and sys.argv[1]!='lib':
    kind = sys.argv[1]
    f1, f2, p1, q1 = setup(kind)
    print('f1 =', f1)
    F = f1 * f2
    I = R.ideal([F, F.derivative(x), F.derivative(y)])
    print('sing ideal dim', I.dimension())
    pts = I.variety(QQbar)
    print('#singular points', len(pts))
    J = R.ideal([f1, f2]); print('mutual length', J.vector_space_dimension(), '#pts', len(J.variety(QQbar)))
    print('y-degree', F.degree(y), 'lc in y', F.polynomial(y).leading_coefficient())
    disc = F.discriminant(y); print('disc x-degree', disc.degree(), 'sqfree part degree', disc.radical().degree() if hasattr(disc,'radical') else None)
