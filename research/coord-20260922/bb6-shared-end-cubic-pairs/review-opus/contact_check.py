# Reviewer's sympy check of s.2: Res_y = (A+B^2-C)^2 - 4 B^2 A, and the stratum degrees / leading coefficients.
import sympy as sp
x, y, al, b, c, e2, c1, e0, t, v1, v2 = sp.symbols('x y al b c e2 c1 e0 t v1 v2')
A = x*(x+al)**2; B = e2*(x-b)+e0; C = (x-b)*(c*(x-b)+c1)**2
f1 = y**2 - A; f2 = (y-B)**2 - C
R = sp.expand(sp.resultant(f1, f2, y)); assert sp.expand(R - ((A+B**2-C)**2 - 4*B**2*A)) == 0
def lead(expr):
    p = sp.Poly(sp.expand(expr), x); return p.degree(), sp.factor(p.LC())
print('generic', lead(R)); print('c=1', lead(R.subs(c, 1))); print('c=-1', lead(R.subs(c, -1)))
print('c=1,e2=0', lead(R.subs({c: 1, e2: 0})))
print('c=-1,e2=0', lead(R.subs({c: -1, e2: 0})))
s3 = {c: 1, e2: 0, al: (2*c1-3*b)/2}
print('III*', lead(R.subs(s3))); print('III*,e0=0', lead(R.subs(s3).subs(e0, 0)))
# (A) along a translate C2 + t v on III: (b,e0) -> (b+t v1, e0+t v2)
RT = R.subs({c: 1, e2: 0}).subs({b: b+t*v1, e0: e0+t*v2}, simultaneous=True)
print('III translate', lead(RT))
print('III* translate', lead(R.subs(s3).subs({b: b+t*v1, e0: e0+t*v2}, simultaneous=True)))
# translate of a III* pair keeps al,c1 fixed: 2al+3(b+t v1)-2c1 = 3 t v1
print('III* pair translated, deg-4 coeff', sp.factor(sp.Poly(sp.expand(R.subs({c:1,e2:0}).subs(b, b+t*v1).subs(al,(2*c1-3*b)/2)), x).coeff_monomial(x**4)))
