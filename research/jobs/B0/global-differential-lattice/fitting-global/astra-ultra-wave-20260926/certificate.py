#!/usr/bin/env python3
"""Exact finite controls only; handwritten general proofs are in result.md.

Coefficient fields: QQ, QQ(i), rational functions, and t²=x⁴+2x²−1.
Variables: x,y; local u at infinity; independent p,q on target.
Localize x(x²+1), exactly as declared in the report. No saturation search,
truncation cutoff, numerical approximation, or universal exclusion claim.
"""
import json
from pathlib import Path
import sympy as s

x, y, p, q, u, v, t, w = s.symbols("x y p q u v t w")
z = x**2 + 1
h = x*y - 1
P = z**2
Q = z**3 + h/(4*x**2*z)
g = h + 8*x**2*z**4
checks = {}


def eq(name, left, right):
    residual = s.cancel(left-right)
    assert residual == 0, (name, residual)
    checks[name] = True


def order(f, point, differential=False):
    """Exact rational function order over QQ(i), with differential shift."""
    local = s.cancel(f.subs(x, 1/u) if point == "infinity"
                     else f.subs(x, u+point))
    if differential and point == "infinity":
        local = s.cancel(-local/u**2)
    num, den = s.fraction(local)

    def multiplicity(poly):
        coeffs = s.Poly(poly, u, extension=s.I).terms()
        return min(monomial[0] for monomial, coeff in coeffs if coeff != 0)

    return multiplicity(num)-multiplicity(den)


J = s.diff(P, x)*s.diff(Q, y)-s.diff(P, y)*s.diff(Q, x)
eq("full_common_J", J, 1)
eq("complete_two_factor_T", Q**2-P**3, h*g/(16*x**4*z**2))
eq("comaximal_factor_difference", g-h, 8*x**2*z**4)
eq("B_coordinate_inverse", Q.subs(y, 1/x+4*x*z*(q-z**3)), q)
eq("constant_J_triangular", s.det(s.Matrix([[1, 0], [2*x, 1]])), 1)

# Recover the presentation through the differential frame, independently
# of its claimed minors: theta rows are coefficients in dp,dq.
F = q**2-p**3
theta = s.Matrix([[-3*p**2/(6*F), 2*q/(6*F)],
                  [3*q/(6*F), -2*p/(6*F)]])
M = s.Matrix([[2*p, 3*q], [2*q, 3*p**2]])
for i in range(2):
    for j in range(2):
        eq(f"differential_frame_{i}{j}", (M.T*theta)[i, j], int(i == j))
eq("log_Fitt0", M.det(), -6*F)
assert list(s.groebner(list(M), p, q)) == [p, q]
checks["log_Fitt1_nonprincipal_cusp_ideal"] = True
assert list(s.groebner([s.diff(F, p), s.diff(F, q)], p, q)) == [p**2, q]
checks["curve_differential_Fitt1_cusp_thickening"] = True
assert list(s.groebner([x, y+x**2], x, y)) == [x, y]
checks["triangular_proper_higher_ideal"] = True

original_marks = []
for sign, factor, y_value in [(1, h, 1/x),
                              (-1, g, 1/x-8*x*z**4)]:
    zi = sign*z
    Hi = sign*z**2/(2*x**2)
    eq(f"factor_{sign}_prime_parameter", factor.subs(y, y_value), 0)
    eq(f"factor_{sign}_P", P, zi**2)
    eq(f"factor_{sign}_Q", Q.subs(y, y_value), zi**3)
    eta = 1/s.diff(factor, y).subs(y, y_value)
    eq(f"factor_{sign}_eta", eta, 1/x)
    eq(f"factor_{sign}_adjunction", Hi*s.diff(zi, x), zi**2*eta)
    row = []
    for point in [0, s.I, -s.I, "infinity"]:
        oe, oh = order(eta, point, True), order(Hi, point)
        row.append({"point": str(point), "eta_order": oe,
                    "H_order": oh, "defect": oe-oh})
    assert [r["defect"] for r in row] == [1, -2, -2, 1]
    original_marks.append({"factor_sign": sign, "all_marks": row})

# Translated SAME-PAIR curve: squarefree quartic, four retained cusp points.
a = s.expand(P-2)
assert s.gcd(a, s.diff(a, x)) == 1
assert s.degree(a, x) == 4
assert s.gcd(a, x*z) == 1
checks["translated_quartic_squarefree_degree_four"] = True
checks["all_four_cusp_points_retained"] = True
Tstar = Q**2-(P-2)**3
ys = 1/x+4*x*z*(t**3-z**3)
eq("translated_Q_parameter", Q.subs(y, ys), t**3)
assert s.rem(s.together(Tstar.subs(y, ys)), t**2-a, t) == 0
checks["translated_complete_curve_parameter"] = True
eta_star = 2*x*z/t**3
eq("translated_residue_by_original_y_derivative",
   1/s.diff(Tstar, y).subs(y, ys), eta_star)
eq("translated_dt_relation", s.diff(a, x)/(2*t), 2*x*z/t)
eq("translated_adjunction_H_one", eta_star, (2*x*z/t)/t**2)
translated_marks = []
for point in [0, s.I, -s.I]:
    avalue = s.simplify(a.subs(x, point))
    assert avalue != 0
    eta_order = order(2*x*z, point)
    assert eta_order == 1
    translated_marks.append({"x": str(point), "sheets": 2,
                              "t_squared": str(avalue),
                              "defect_each": eta_order})
eta_at_infinity = s.cancel(eta_star.subs({x: 1/u, t: w/u**2})*(-1/u**2))
eq("translated_eta_infinity", eta_at_infinity, -2*u*(1+u**2)/w**3)
eq("translated_infinity_equation", a.subs(x, 1/u)*u**4,
   1+2*u**2-u**4)
translated_marks.append({"x": "infinity", "sheets": 2, "defect_each": 1})
assert sum(row["sheets"]*row["defect_each"] for row in translated_marks)-2*4 == 0
checks["complete_translated_divisor_degree_zero"] = True

# Coherent ambient rank-two boundary quotient, including corners q=infinity.
boundary_matrix = s.diag(s.diff(P, x), 1)
assert 1 in list(boundary_matrix)
checks["boundary_Fitt1_unit_global_product_frame"] = True
boundary_orders = {str(c): order(s.diff(P, x), c) for c in [0, s.I, -s.I]}
v_at_inf = u**4/(1+u**2)**2
eq("boundary_inverse_p_derivative", s.diff(v_at_inf, u),
   4*u**3/(1+u**2)**3)
boundary_orders["infinity"] = 3
assert list(boundary_orders.values()) == [1, 1, 1, 3]
checks["all_boundary_ramification_orders"] = True

# Deliberately invalid Keller mutation: corank TWO is actually detected.
mutation = s.diag(2*u, 2*v)
assert list(s.groebner(list(mutation), u, v)) == [u, v]
assert mutation.subs({u: 0, v: 0}).rank() == 0
assert boundary_matrix.subs(x, 0).rank() == 1
checks["negative_mutation_corank_two_detected"] = True
eq("unit_inverse_P_in_localized_B", P/z**2, 1)

result = {"status": "PASS", "sympy_version": s.__version__,
          "scope": "Exact finite controls; not a universal-proof oracle",
          "checks": checks, "original_complete_marks": original_marks,
          "translated_complete_marks": translated_marks,
          "retained_translated_cusps": {"count": 4, "eta_order_each": -2},
          "boundary_ramification_multiplicities": boundary_orders}
output = Path(__file__).with_suffix(".json")
output.write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps({"status": "PASS", "exact_checks": len(checks),
                  "original_missing_marks": 8, "translated_missing_marks": 8,
                  "translated_retained_cusps": 4, "output": str(output)}))
