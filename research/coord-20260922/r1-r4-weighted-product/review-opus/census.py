# exact census: #distinct mutual points of two polynomial curves, and whether any is a singular point of the union's components
import sys
from sage.all import *
T = PolynomialRing(QQ, 't'); t = T.gen(); R = PolynomialRing(QQ, 'x,y'); x, y = R.gens()
S3 = PolynomialRing(QQ, 'X0,Y0,tt'); X0, Y0, tt = S3.gens()
def implicit(p, q):
    r = (p(tt) - X0).resultant(q(tt) - Y0, tt); f = R(r(x, y, 0)); return f / f.lc()
cs = [tuple(T(sage_eval(s.replace('^', '**'), locals={'t': t})) for s in part.split(',')) for part in sys.argv[1].split(';')]
f1, f2 = [implicit(p, q) for p, q in cs]
J = R.ideal([f1, f2]); print('kappas', [q.lc()**p.degree() / p.lc()**q.degree() for p, q in cs])
print('intersection length', J.vector_space_dimension(), 'distinct points', len(J.variety(QQbar)))
for f in (f1, f2):
    print('mutual points singular on a component:', R.ideal([f1, f2, f.derivative(x), f.derivative(y)]).dimension() >= 0,
          '| self-sing points', len(R.ideal([f, f.derivative(x), f.derivative(y)]).variety(QQbar)))
