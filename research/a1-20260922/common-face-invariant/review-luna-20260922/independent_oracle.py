#!/usr/bin/env python3
"""Clean-room checks for the common-face control.

The norm is computed as a determinant of multiplication by Abar in
QQ(u)[z]/(H), rather than with SymPy's resultant routine.  The source
polynomials are rebuilt in the (x,y) source frame and the chart is obtained
by substitution, independently of the author's checker.
"""

import sympy as sp


u, c, z, X, s, t, x, y = sp.symbols("u c z X s t x y")


def zero(expr):
    return sp.cancel(expr) == 0


def J(f, g, a, b):
    return sp.expand(sp.diff(f, a) * sp.diff(g, b)
                     - sp.diff(f, b) * sp.diff(g, a))


# Rebuild the source map after the linear frame change x=s+t, y=t.
frame = {s: x - y, t: y}
g = sp.expand((s**3 * t + s).subs(frame, simultaneous=True))
P = sp.expand((s**3 * t + s)**2 + t).subs(frame, simultaneous=True)
Q = sp.expand(-(s**3 * t + s)**3).subs(frame, simultaneous=True)
assert (sp.Poly(P, x, y).total_degree(),
        sp.Poly(Q, x, y).total_degree()) == (8, 12)
assert sp.Poly(P, y).LC() == sp.Poly(Q, y).LC() == 1
assert zero(J(P, Q, x, y)
            - 3 * g**2 * (3 * (x - y)**2 * y + 1))

# The actual bundle chart, obtained from x=u^-1 and y=u^3 c-u^2.
chart = {x: u**-1, y: u**3 * c - u**2}
A = sp.expand(P.subs(chart, simultaneous=True))
B = sp.expand(Q.subs(chart, simultaneous=True))
assert sp.Poly(A, c, u).degree(c) == 8
assert sp.Poly(B, c, u).degree(c) == 12
assert (sp.Poly(A, c).LC(), sp.Poly(B, c).LC()) == (u**24, u**36)

# Laurent chart and its full repeated common face.
abar = sp.expand(P.subs({x: u**-1, y: z - u**2}, simultaneous=True))
H = sp.expand(z * (z - u**-1)**3)
Hc = sp.expand(H.subs(z, u**3 * c))
assert zero(abar.subs(z, u**3 * c) - A)
assert zero(Hc - c * (u**4 * c - 1)**3)
a0 = sp.expand(abar.subs(z, 0))
a1 = sp.expand(abar.subs(z, u**-1))

# Matrix norm: columns are multiplication by Abar on 1,z,z^2,z^3 modulo H.
field = sp.QQ.frac_field(u)
Hp = sp.Poly(H, z, domain=field)
columns = []
for power in range(4):
    product = sp.Poly(sp.expand(abar * z**power), z, domain=field)
    remainder = product.rem(Hp)
    columns.append([remainder.nth(i) for i in range(4)])
matrix = sp.Matrix(4, 4, lambda i, j: columns[j][i])
norm_matrix = sp.expand((matrix - X * sp.eye(4)).det())
norm_product = sp.expand((a0 - X) * (a1 - X)**3)
assert zero(norm_matrix - norm_product), "matrix norm with multiplicity"

# Clear the lone u^-1 contribution in the repeated factor.
F = sp.Poly(sp.expand((a0 - X) * (u * (a1 - X))**3), u)
assert F.degree() == 67 and F.LC() == 1
F_at_A = sp.expand(F.as_expr().subs(X, A))
quotient, remainder = sp.div(sp.Poly(F_at_A, c, domain=field),
                             sp.Poly(Hc, c, domain=field))
assert remainder.is_zero

# The displayed factorization gives every r at once: if F_at_A=Hc*K,
# then F_at_A**r=Hc**r*K**r.  Avoid expanding the large third power here.
assert zero(F_at_A - Hc * quotient.as_expr())

# The control's source Jacobian is nonconstant, and u=1/(s+t) has a pole on
# the retained line.  This is the scope separator from a Keller example.
source_g = s**3 * t + s
source_P = source_g**2 + t
source_Q = -source_g**3
source_J = J(source_P, source_Q, s, t)
assert zero(source_J - 3 * source_g**2 * (3 * s**2 * t + 1))
assert source_J.has(s, t)
assert sp.denom(sp.cancel(1 / (s + t))) == s + t

print("PASS-INDEPENDENT-MATRIX-NORM; repeated multiplicity=3; degree=67; all-r by factorization")
