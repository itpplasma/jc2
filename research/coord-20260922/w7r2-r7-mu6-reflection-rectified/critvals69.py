# Singular fibres of f_1 = g(x,y^2) off C_1: critical values of phi(x)=g(x,0) other than 0.
from sympy import symbols, resultant, factor, Poly, discriminant, diff, expand
x, c = symbols('x c')
phi = x*(8*x**4 - 12*x**2 + 3)**2
Qc = 24*x**4 - 20*x**2 + 1
print("disc(24x^4-20x^2+1) =", discriminant(Qc, x), " (nonzero => 4 simple extra critical points)")
cv = factor(resultant(Qc, phi - c, x)); print("critical-value polynomial:", cv)
r0 = resultant(Qc, phi, x); print("resultant at c=0:", r0, "(nonzero => 0 not an extra critical value)"); print("disc of quartic in c:", discriminant(19683*c**4 - 110080*c**2 + 131072, c))
