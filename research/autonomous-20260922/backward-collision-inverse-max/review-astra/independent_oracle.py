"""Independent exact audit of the collision relation and all-line incidence.

No author module is imported.  The main oracle passes to unordered-pair
coordinates and eliminates two different incidence equations by a 4-by-4
Sylvester determinant.  Arithmetic is over Q; the existence conclusions in
the review are over C.  The only localizations are u(u^2-1) and, for
nonhorizontal lines in the quotient, r(r^2-4).
"""

import sympy as s

u, y, v, yp, r, z, b, c, k = s.symbols("u y v yp r z b c k")
checks = []


def zero(name, expression):
    assert s.cancel(expression) == 0, name
    checks.append(name)


def check(name, condition):
    assert condition, name
    checks.append(name)


def quadratic_sylvester(first, second, variable):
    aa, ab, ac = s.Poly(first, variable).all_coeffs()
    ba, bb, bc = s.Poly(second, variable).all_coeffs()
    matrix = s.Matrix(
        [[aa, ab, ac, 0], [0, aa, ab, ac],
         [ba, bb, bc, 0], [0, ba, bb, bc]]
    )
    return s.expand(matrix.det(method="domain-ge"))


# Reconstruct the rational graph directly, including a Bezout certificate
# that its displayed polynomial equations admit no points on the deleted set.
h = u**2 + u**-2 + 1 / (u - 1 / u)**2
d = u**2 * (u**2 - 1)**2
n = s.cancel(d * (1 + u**2) * h)
partner_u = 1 / u
partner_y = -u**2 * y + (1 + u**2) * h
source_x = u + y**2
partner_x = partner_u + partner_y**2
bezout_d, bezout_n, bezout_one = s.gcdex(d, n, u)
zero("denominator_Bezout_identity", bezout_d * d + bezout_n * n - 1)
check("Bezout_gcd_is_one", bezout_one == 1)
graph_second = d * (yp + u**2 * y) - n
zero(
    "unit_certificate_in_graph_ring",
    d * (bezout_d + bezout_n * (yp + u**2 * y))
    - 1 - bezout_n * graph_second,
)
check("deleted_points_have_nonzero_numerator", [n.subs(u, a) for a in (0, 1, -1)] == [1, 2, 2])
zero("graph_first_equation", u * partner_u - 1)
zero("graph_second_equation", graph_second.subs(yp, partner_y))
zero("involution_in_reconstructed_coordinates", partner_y.subs({u: partner_u, y: partner_y}, simultaneous=True) - y)
zero("area_form_from_wedge_coefficients", s.diff(partner_u, u) * s.diff(partner_y, y) - 1)
zero(
    "source_coordinate_difference_unit",
    u * ((source_x - partner_x) - (y + partner_y) * (y - partner_y))
    / (u**2 - 1) - 1,
)
G = (u**3 - u**-3) / 3 + u - 1 / u - 1 / (u - 1 / u)
zero("primitive_from_pullback_of_minus_y_du", -partner_y * s.diff(partner_u, u) + y - s.diff(G, u))
zero("primitive_is_anti_invariant", G.subs(u, 1 / u) + G)

# Independently use the free-involution quotient.  The inverse formula
# Y=h+(1-u^-2)z identifies its ring with
# Q[r,z,(r^2-4)^-1][u]/(u^2-r*u+1).
D = r**2 - 4
H = (r**2 - 3)**2
hq = H / D
rq = u + 1 / u
zq = u**2 * (y - h) / (u**2 - 1)
zero("quotient_parameter_h", h - hq.subs(r, rq))
zero("quotient_r_invariant", rq.subs(u, partner_u) - rq)
zero("quotient_z_invariant", zq.subs({u: partner_u, y: partner_y}, simultaneous=True) - zq)
zero("quotient_inverse_Y", h + (1 - u**-2) * zq - y)
zero("quadratic_cover_equation", u**2 - rq * u + 1)
zero("quadratic_cover_derivative_is_unit", (2 * u - rq)**2 - D.subs(r, rq))

# Compute the line coefficients from the two source points, and compare
# with coefficients derived in quotient coordinates.
yq = h + (1 - u**-2) * z
ytq = h + (1 - u**2) * z
xq = u + yq**2
xtq = 1 / u + ytq**2
a = u - 1 / u
secant = [(yq - ytq) / a, (xtq - xq) / a, (xq * ytq - xtq * yq) / a]
sum_y = 2 * hq - D * z
product_y = hq**2 - hq * D * z - D * z**2
quotient_secant = [r * z, -1 - r * z * sum_y, hq + (2 - r**2) * z + r * z * product_y]
for index, (actual, expected) in enumerate(zip(secant, quotient_secant)):
    zero(f"quotient_secant_coefficient_{index}", actual - expected.subs(r, rq))

# All horizontal lines: r=0 gives [0:-1:-9/4+2z].  The other branch
# z=0 has Y=H/D, so each horizontal fibre is finite as well.
horizontal = [s.cancel(entry.subs(r, 0)) for entry in quotient_secant]
check("horizontal_secant_direction", horizontal[:2] == [0, -1])
zero("arbitrary_horizontal_line_witness", horizontal[2].subs(z, (k + s.Rational(9, 4)) / 2) - k)
check("other_horizontal_branch_has_finite_roots", s.Poly(H - k * D, r).degree() == 4)

# A nonhorizontal line is X+bY+c=0.  Its coefficient equalities yield
# E1=E2=0.  They are obtained from the quotient secant, not the author's
# quadratic in Y.  Their leading z coefficient is a unit when rD!=0.
E1 = r * D**2 * z**2 - r * (b * D + 2 * H) * z - D
E2 = r * D**3 * z**2 + r * (c * D**2 + H**2 + b * H * D) + (r**2 - 2) * D**2
zero("nonhorizontal_first_coefficient_equation", E1 - D * (quotient_secant[1] - b * quotient_secant[0]))
zero(
    "nonhorizontal_second_coefficient_equation",
    E2 - (
        -r * D**2 * (quotient_secant[2] / quotient_secant[0] - c)
        - H * E1 / z
    ),
)
U = b * D + 2 * H
K = r * (c * D**2 + H**2 + b * H * D) + (r**2 - 1) * D**2
zero("linear_elimination_identity", E2 - D * E1 - (r * D * U * z + K))
F = s.expand(D * K**2 + r * U**2 * K - r * D**2 * U**2)
quotient_determinant = quadratic_sylvester(E1, E2, z)
zero("independent_Sylvester_determinant", quotient_determinant - r**2 * D**3 * F)
Fpoly = s.Poly(F, r)
check("uniform_degree_twenty", Fpoly.degree() == 20 and Fpoly.LC() == 1)
check("no_deleted_or_horizontal_root", [Fpoly.eval(t) for t in (0, 2, -2)] == [-1024, 16, 16])
zero("nonhorizontal_root_cannot_have_z_zero", E1.subs(z, 0) + D)

# Independently eliminate the actual original-point incidences with a
# second Sylvester matrix.  This verifies the degree-40 author resultant
# against the separately derived unordered-pair eliminant.
incidence_first = y**2 + b * y + u + c
incidence_second = s.cancel(d**2 * (partner_x + b * partner_y + c))
source_determinant = quadratic_sylvester(incidence_first, incidence_second, y)
zero("ordered_vs_unordered_incidence_elimination", source_determinant - u**20 * F.subs(r, rq))
source_poly = s.Poly(source_determinant, u)
check("uniform_degree_forty", source_poly.degree() == 40 and source_poly.LC() == 1)
check("source_exceptional_values", [source_poly.eval(t) for t in (0, 1, -1)] == [1, 16, 16])
check("pure_horizontal_parameters_rejected_for_other_lines", [source_poly.eval(t) for t in (s.I, -s.I)] == [-1024, -1024])

# Two independent negative mutations test decisive geometric hypotheses.
# 1. Remove the nonlinear source shear X=u+Y^2.  The same closed, free,
# symplectic relation then misses every vertical line X=k.  The following
# is a unit certificate for the two vertical-incidence equations on U.
zero("mutation_linear_source_chart_misses_all_vertical_lines", ((1 - k * u) - u * (u - k)) / (1 - u**2) - 1)
# 2. Remove the pole at u=+/-1.  Keeping those points deleted leaves a
# nonclosed graph; taking its closure admits the following diagonal point.
mutated_partner_y = -u**2 * y + (1 + u**2) * (u**2 + u**-2)
check("mutation_graph_closure_meets_diagonal", mutated_partner_y.subs({u: 1, y: 2}) == 2)
check("original_graph_rejects_same_limit", graph_second.subs({u: 1, y: 2, yp: 2}) == -2)

for name in checks:
    print("PASS", name)
print(f"INDEPENDENT-COLLISION-AUDIT-PASS; SymPy {s.__version__}; {len(checks)} exact checks; quotient degree 20; ordered degree 40")
