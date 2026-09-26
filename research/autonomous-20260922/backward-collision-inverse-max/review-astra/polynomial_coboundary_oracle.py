"""Independent controls for the polynomial-coboundary obstruction.

Exact arithmetic over Q(a), with a != 0 in the local model.  The universal
theorem is proved in the independent review; the finite rank checks below
cover every weighted leading polynomial in the declared degree range.
An additional family calibrates high-degree cancellation for all N >= 1.
No author code is imported.
"""

import sympy as sp

s, Z, T, a, L, I, N = sp.symbols("s Z T a L I N")
u, y = sp.symbols("u y")
checks = []


def zero(name, expression):
    assert sp.cancel(expression) == 0, name
    checks.append(name)


def check(name, condition):
    assert condition, name
    checks.append(name)


# The exact local reflection includes a nonzero even regular tail; its
# invariants still allow substantial cancellation between different Z powers.
C = a / s**2 + 2 + 5 * s**2


def reflect(expression):
    return expression.subs({s: -s, Z: C - Z}, simultaneous=True)


zero("local_reflection_is_an_involution", reflect(C - Z) - Z)
local_invariant = s**2 * Z**2 - s**2 * C * Z
local_linear = s * Z
zero("local_quadratic_exact_invariant", reflect(local_invariant) - local_invariant)
zero("local_linear_simple_pole", local_linear - reflect(local_linear) - s * C)
check("local_quadratic_coefficients_regular", sp.cancel(local_invariant).is_polynomial(s, Z, a))

# This identity is in the polynomial/exponent algebra with I and L
# independent: once tau(I)=I and tau(L)=L-sC are proved above, it proves
# K_N=L+I^N has scalar coboundary sC for EVERY positive integer N.
zero("all_N_cancellation_identity", (L + I**N) - ((L - s * C) + I**N) - s * C)
for exponent in (1, 4, 17):
    K = sp.expand(local_linear + local_invariant**exponent)
    # Compose in Q(s,a)[Z], avoiding expression-tree expansion of a
    # high power of the full Laurent reflection.
    field = sp.QQ.frac_field(s, a)
    reflected_polynomial = sp.Poly(K.subs(s, -s), Z, domain=field).compose(
        sp.Poly(C - Z, Z, domain=field)
    )
    check(
        f"full_high_degree_reflection_N_{exponent}",
        (sp.Poly(K, Z, domain=field) - reflected_polynomial
         - sp.Poly(s * C, Z, domain=field)).is_zero,
    )
    polynomial = sp.Poly(K, Z)
    check(f"sharp_top_degree_N_{exponent}", polynomial.degree() == 2 * exponent)
    zero(f"sharp_top_valuation_N_{exponent}", polynomial.LC() - s**(2 * exponent))
    # At weight ord(s)=1, ord(Z)=-2 the initial polynomial is
    # [T(T-a)]^N, with zeros of multiplicity N at both 0 and a.
    lowest = sp.Poly(sp.expand(K.subs(Z, T / s**2) * s**(2 * exponent)), s).eval(0)
    zero(f"sharp_weighted_initial_N_{exponent}", lowest - (T * (T - a))**exponent)

# Exhaustive linear-algebra controls on the actual forbidden leading spaces,
# not a selection of sparse K ansatzes.  Normalize a=1 by T -> a*T; this
# change is invertible for every nonzero complex a.  For each indicated m,r,
# every allowable K0 is in span(T^k,...,T^m), k=ceil(-r/2).
rank_sectors = 0
for degree in range(1, 13):
    for weight in range(-2 * degree, -degree):
        minimum_power = (-weight + 1) // 2
        parity = -1 if weight % 2 else 1
        columns = []
        for power in range(minimum_power, degree + 1):
            obstruction = sp.Poly(T**power - parity * (1 - T)**power, T)
            columns.append([obstruction.nth(j) for j in range(degree + 1)])
        matrix = sp.Matrix.hstack(*(sp.Matrix(column) for column in columns))
        check(f"forbidden_initial_space_m_{degree}_r_{weight}", matrix.rank() == len(columns))
        rank_sectors += 1

# Boundary mutation: without a nonzero double pole, the valuation conclusion
# is false.  Constant reflection coefficient admits a degree-two invariant
# whose leading coefficient has valuation zero.
regular_reflection = a - Z
mutated_invariant = Z**2 - a * Z
zero("double_pole_hypothesis_is_essential", mutated_invariant.subs(Z, regular_reflection) - mutated_invariant)
check("mutation_violates_positive_top_valuation", sp.Poly(mutated_invariant, Z).LC() == 1)

# Recover the two actual finite-divisor charts and the odd scalar primitive
# directly from the source rational involution.
h = u**2 + u**-2 + u**2 / (u**2 - 1)**2
partner_y = -u**2 * y + (1 + u**2) * h
sigma = u - 1 / u
theta = u + 1 / u
G = (u**3 - u**-3) / 3 + u - 1 / u - u / (u**2 - 1)
zero("source_h_in_signed_parameter", h - (sigma**2 + 2 + sigma**-2))
zero("source_G_in_signed_parameter", G - (sigma**3 / 3 + 2 * sigma - 1 / sigma))
zero("source_t_squared", theta**2 - sigma**2 - 4)
zero("source_reflection_of_fibre_coordinate", partner_y / u - (theta * h - u * y))
zero("rho_commutes_with_tau_y", partner_y.subs(u, -u) - partner_y)
zero("rho_commutes_with_tau_u", (1 / u).subs(u, -u) + 1 / u)
zero("G_is_rho_odd", G.subs(u, -u) + G)
zero("G_is_tau_anti_invariant", G.subs(u, 1 / u) + G)
for epsilon in (1, -1):
    check(f"signed_parameter_is_uniformizer_{epsilon}", sp.diff(sigma, u).subs(u, epsilon) == 2)
    check(f"nonzero_double_pole_{epsilon}", sp.limit(sigma**2 * theta * h, u, epsilon) == 2 * epsilon)
    check(f"G_has_nonzero_simple_pole_{epsilon}", sp.residue(G, u, epsilon) == -sp.Rational(1, 2))

# Rational anti-invariance is deliberately insufficient: the regular-on-U
# rational solution exists and has exactly the prohibited finite source poles.
zero("rational_solution_is_not_the_missing_producer", G / 2 - G.subs(u, 1 / u) / 2 - G)

# Independent global mutation.  Removing the two finite poles produces an
# actual polynomial source coboundary and verifies the corresponding form.
h0 = u**2 + u**-2
G0 = (u**3 - u**-3) / 3 + u - 1 / u
H0 = u**3 / 3 + u
zero("finite_pole_removal_admits_polynomial_coboundary", H0 - H0.subs(u, 1 / u) - G0)
zero("mutated_primitive_still_matches_area_form", sp.diff(G0, u) - (1 + u**-2) * h0)
check("mutated_source_primitive_is_polynomial", H0.is_polynomial(u))

for name in checks:
    print("PASS", name)
print(
    f"INDEPENDENT-POLYNOMIAL-COBOUNDARY-PASS; SymPy {sp.__version__}; "
    f"{len(checks)} exact checks; {rank_sectors} complete leading spaces; "
    "all-N sharp cancellation identity; explicit degree-34 replay"
)
