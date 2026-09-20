import sympy as sp
x,a,b = sp.symbols('x a b')
y = sp.Function('y')
# on C: y^2 = x^3 + a x + b,  y' = (3x^2+a)/(2y)
Y = sp.symbols('Y', positive=True)   # stands for y
yp = (3*x**2+a)/(2*Y)
LHS = x*yp                                   # x dy / dx
RHS = sp.Rational(3,5)*(Y + x*yp) - sp.Rational(2,5)*(a*x + sp.Rational(3,2)*b)/Y
diff = sp.simplify(sp.together(LHS-RHS))
num = sp.numer(sp.cancel(diff))
# reduce modulo Y^2 - (x^3+ax+b)
red = sp.simplify(sp.rem(sp.Poly(sp.expand(num), Y).as_expr(), Y**2-(x**3+a*x+b), Y))
print("LHS-RHS numerator reduced mod (Y^2-(x^3+ax+b)) =", sp.expand(red))
print("=> x dy = (3/5) d(xy) - (2/5)(a x + 3b/2) dx/y   on C   :", sp.expand(red)==0)
