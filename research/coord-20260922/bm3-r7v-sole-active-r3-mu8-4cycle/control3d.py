# 3D control (docs/control-normalization.md, Theorem C): Jacobian, and the
# branch locus of its normalization a=(c t^3-2t^2+b t)/2 over c!=0.
from sympy import symbols, Matrix, expand, discriminant, factor, simplify
x, y, z, t, a, b, c = symbols('x y z t a b c')
h = 1 + x*y
A = h**3*z + y**2*h*(4 + 3*x*y); B = y + 3*x*h**2*z + 3*x*y**2*(4 + 3*x*y); C = 2*x - 3*x**2*y - x**3*z
J = Matrix([A, B, C]).jacobian([x, y, z]).det()
print("Jacobian:", simplify(expand(J)))
D = factor(discriminant(c*t**3 - 2*t**2 + b*t - 2*a, t))
print("branch surface (discriminant in t):", D)
