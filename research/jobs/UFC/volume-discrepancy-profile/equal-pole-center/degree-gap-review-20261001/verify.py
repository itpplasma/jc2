"""Exact behavioral oracle for the false degree-difference claim and repair."""
import json
import sympy as s

u, t, x, y = s.symbols('u t x y')
z = y - x
xx = u**-3 * (1 + u**6 * t)
zz = u**-2 * (1 + u**6 * t)
yy = xx + zz
P = z**3 - x**2
sub = {x: xx, y: yy}
gcd = s.gcd(3, 1)
checks = {
    'chart_inverse_u': s.cancel(zz / xx - u) == 0,
    'chart_inverse_t': s.cancel((u**3 * xx - 1) / u**6 - t) == 0,
    'rho_expression': s.cancel(yy / xx - 1) == u,
    'polynomial_residue': s.expand(P.subs(sub) - t*(1+u**6*t)**2) == 0,
    'source_degree_is_3': s.Poly(P, x, y).total_degree() == 3,
    'degree_3_term_leading_order': s.limit(u**6 * zz**3, u, 0) == 1,
    'degree_2_term_leading_order': s.limit(u**6 * (-xx**2), u, 0) == -1,
    'false_difference_claim_rejected': (3-2) % (3/gcd) != 0,
    'correct_degree_difference': (3-2) % (1/gcd) == 0,
    'correct_root_order_difference': (3-0) % (3/gcd) == 0,
    'degree_bound_attained': s.Poly(P, x, y).total_degree() == 3/gcd,
    'mutated_sign_has_pole': s.expand((z**3+x**2).subs(sub)).coeff(u, -6) == 2,
    'mutated_center_fails_rho': s.cancel(yy/xx-2).subs(u, 0) == -1,
}
if not all(checks.values()):
    raise AssertionError(checks)
print(json.dumps({'result': 'PASS', 'checks': checks}, indent=2))
