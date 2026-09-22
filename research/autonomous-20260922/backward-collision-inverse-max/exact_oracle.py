"""Exact author checks for the closed planar secant countercontrol.

Run with .venv/bin/python.  SymPy's direct resultant computation is
compared to the independently derived quadratic norm in the proof.
This is not an independent mathematical review.
"""

import sympy as s

u, y, b, c = s.symbols("u y b c")
h = u**2 + u**-2 + u**2 / (u**2 - 1)**2
d = u**2 * (u**2 - 1)**2
n = (u**2 + 1) * ((u**4 + 1) * (u**2 - 1)**2 + u**4)
up = 1 / u
yp = -u**2 * y + (u**2 + 1) * h
x = u + y**2
xp = up + yp**2
checks = []


def zero(name, expr):
    assert s.cancel(expr) == 0, name
    checks.append(name)


zero("rational_map_numerator", yp - (-u**2 * y + n / d))
zero("invariant_h", h.subs(u, 1 / u) - h)
zero("involution_u", up.subs(u, up, simultaneous=True) - u)
zero("involution_y", yp.subs({u: up, y: yp}, simultaneous=True) - y)
zero("area_determinant", s.det(s.Matrix([up, yp]).jacobian([u, y])) - 1)
zero("graph_equation", d * (yp + u**2 * y) - n)
zero(
    "unimodular_coordinate_difference",
    u * (x - xp) / (u**2 - 1)
    - u * (y + yp) * (y - yp) / (u**2 - 1)
    - 1,
)
assert s.gcd(s.Poly(d, u), s.Poly(n, u)) == s.Poly(1, u)
checks.append("graph_closed_denominator_bezout")

primitive = u**3 / 3 + u - 1 / u - 1 / (3 * u**3) - u / (u**2 - 1)
zero("exact_area_primitive", s.diff(primitive, u) - (1 + u**-2) * h)

# Direct incidences for every horizontal line; u=i is allowed and distinct.
zero("horizontal_partner_y", yp.subs(u, s.I) - y)
zero("horizontal_partner_x", xp.subs(u, s.I) - (y**2 - s.I))
assert (x - xp).subs(u, s.I).simplify() == 2 * s.I
checks.append("horizontal_points_distinct")

# A separate exact rational nonhorizontal witness, checked in the original
# coordinates without using the resultant or quadratic norm.
p = {u: s.Rational(2), y: s.Rational(0)}
px, py = x.subs(p), y.subs(p)
qx, qy = s.cancel(xp.subs(p)), s.cancel(yp.subs(p))
witness_b = s.cancel((px - qx) / (qy - py))
witness_c = -px - witness_b * py
zero("rational_line_first_point", px + witness_b * py + witness_c)
zero("rational_line_second_point", qx + witness_b * qy + witness_c)
assert px != qx and py != qy
checks.append("rational_line_points_distinct")

# The decisive universal oracle: eliminate y directly from the two actual
# line equations, then compare to the hand-derived norm expression.
f = y**2 + b * y + u + c
num = n - u**2 * d * y
g = s.expand(num**2 + b * d * num + d**2 * (1 / u + c))
assert s.Poly(g, u, y, b, c).is_multivariate
linear = s.rem(s.Poly(g, y), s.Poly(f, y)).as_expr()
a_coeff = -u**2 * d * (2 * n + b * d * (u**2 + 1))
b_coeff = n**2 - u**4 * d**2 * (u + c) + b * d * n + d**2 * (1 / u + c)
zero("quadratic_remainder", linear - a_coeff * y - b_coeff)
direct_resultant = s.Poly(s.resultant(f, g, y), u)
norm = s.Poly(s.expand(b_coeff**2 - b * a_coeff * b_coeff + (u + c) * a_coeff**2), u)
assert direct_resultant == norm
checks.append("direct_resultant_equals_independent_norm")
assert direct_resultant.degree() == 40 and direct_resultant.LC() == 1
checks.append("uniform_monic_degree_40")
assert direct_resultant.eval(0) == 1
assert direct_resultant.eval(1) == 16
assert direct_resultant.eval(-1) == 16
checks.append("all_resultant_roots_in_allowed_source")

# A deliberately mutated control loses the crucial closed, free graph:
# deleting the pole term makes (u,y)=(1,2) an actual fixed point.
mutated_h = u**2 + u**-2
mutated_yp = -u**2 * y + (1 + u**2) * mutated_h
assert up.subs(u, 1) == 1
assert mutated_yp.subs({u: 1, y: 2}) == 2
assert n.subs(u, 1) == 2 and d.subs(u, 1) == 0
checks.append("pole_removal_mutation_has_fixed_point")

for check in checks:
    print("PASS", check)
print("Rational line witness: X + (%s) Y + (%s) = 0" % (witness_b, witness_c))
print("AUTHOR EXACT CHECKS PASSED; no independent review or JC2 closure claimed.")
