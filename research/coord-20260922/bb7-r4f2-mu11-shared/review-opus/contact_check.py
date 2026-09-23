# Reviewer's check of (A)/affine count: for D={x^2=y^3} and translates of partners through [1:0:0],
# affine intersection count = x-resultant degree after a generic linear change (sympy, not Sage).
# Prediction (s.3): count 2n for every translate when D' smooth (m|n); equal ratio (2,3) may vary.
import sympy as sp, random
x, y, s = sp.symbols('x y s')
random.seed(11)
def imp(px, py): return sp.Poly(sp.resultant(px - x, py - y, s), x, y).as_expr()
D = x**2 - y**3
cases = {  # name: (param x(s), param y(s), n)
 'line m=0 (y=c)':        (s, sp.Integer(1), 1),
 'graph (1,2)':           (s**2 + s/3, s, 2),
 'graph (1,3)':           (s**3 + s, s, 3),
 'graph (1,4)':           (s**4 - 2*s**2 + s, s, 4),
 'nongraph (2,4) smooth': (s - s**4, -s**2, 4),   # {y + (x+y^2)^2 = 0}
 'CONTROL nodal (2,3)':   (s**3 - 3*s/4, s**2, 3),  # equal ratio with D
}
def count(f):
    g1 = D.subs({x: x + sp.Rational(2,9)*y}, simultaneous=True); g2 = f.subs({x: x + sp.Rational(2,9)*y}, simultaneous=True)
    r = sp.Poly(sp.resultant(sp.expand(g1), sp.expand(g2), y), x); return r.degree()
for name, (px, py, n) in cases.items():
    f = imp(px, py); out = []
    for w in [(0, 0), (sp.Rational(1,5), sp.Rational(2,7)), (sp.Rational(-3,4), sp.Rational(5,3)), (0, sp.Rational(1,2))]:
        fw = sp.expand(f.subs({x: x - w[0], y: y - w[1]}, simultaneous=True)); out.append(count(fw))
    sm = sp.Poly(f, x, y); sing = sp.solve([f, sp.diff(f, x), sp.diff(f, y)], [x, y], dict=True)
    print(f'{name:24s} n={n} deg={sm.total_degree()} affine counts {out} predicted 2n={2*n} sing={sing}')
