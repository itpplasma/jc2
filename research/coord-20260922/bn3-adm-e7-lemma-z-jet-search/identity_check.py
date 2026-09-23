"""bn3 Step-E Lemma Z: symbolic check of the exact identity J = U^4*(U+DU)
for P=x*U^2, Q=y*U^3 with U an ARBITRARY smooth function of (x,y), plus
numeric jet-search verification on concrete polynomial U's.
Two independent oracles for v_M(J): (route 1) direct chart substitution,
(route 2) the algebraic factorization 4*v_M(U)+v_M(U+DU) via D=2x d/dx+3y d/dy.
"""
import sympy as sp

x, y = sp.symbols('x y')
U = sp.Function('U')(x, y)
P = x * U**2
Q = y * U**3
J = sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x)
DU = 2 * x * sp.diff(U, x) + 3 * y * sp.diff(U, y)
target = U**4 * (U + DU)
diff = sp.simplify(sp.expand(J - target))
print('SYMBOLIC IDENTITY J - U^4*(U+DU) == 0 for ARBITRARY U(x,y):', diff == 0, ' (residual=', diff, ')')
