"""Numeric branch-growth oracle on the Briancon polynomial (definition copied from
research/coord-20260922/briancon-drop-site/README.md), after the linear source
change X=x+2y, Y=y so that it is monic in y up to a constant."""
import mpmath as mp, sympy as z
import oracle_branches as ob
X, Y = z.symbols('X Y')
s0 = X*Y + 1; p0 = X*s0 + 1
u = z.expand(p0**2*(s0**2 + Y) - z.Rational(5, 3)*p0*s0 - s0/3)
xs, ys = z.symbols('x y')
Pxy = z.expand(u.subs({X: xs + 2*ys, Y: ys}, simultaneous=True))
lc = z.Poly(Pxy, ys).LC()
print('deg_y =', z.degree(Pxy, ys), ' lc_y =', lc)
f = z.lambdify((xs, ys), Pxy, 'mpmath')
# oracle_branches.make expects P(s,t) with x=s+t, y=t; feed f directly instead
ob.T = mp.mpc('0.7', '0.3')
for row in ob.exponents(lambda x, y: f(x, y), int(z.degree(Pxy, ys))):
    print('   y/x=%.3f  alpha=%.4f' % row[:2])
