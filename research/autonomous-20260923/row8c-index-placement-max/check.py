#!/usr/bin/env python3
"""Exact behavioral calibrations; no mathematical proof is replaced by this run."""

import json
from math import gcd
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
t, u, z, x, y, s = sp.symbols("t u z x y s")


def determinant(p, q, a, b):
    return sp.cancel(sp.diff(p, a) * sp.diff(q, b)
                     - sp.diff(p, b) * sp.diff(q, a))


def order_at_zero(expr, variable):
    numerator, denominator = sp.fraction(sp.cancel(expr))

    def polynomial_order(poly):
        terms = sp.Poly(poly, variable).terms()
        assert terms and any(coefficient != 0 for _, coefficient in terms)
        return min(power[0] for power, coefficient in terms if coefficient != 0)

    return polynomial_order(numerator) - polynomial_order(denominator)


results = {"status": "PASS", "scope": "exact calibrations, not source existence"}

# A whole finite normalization can be read directly:
# P=z^h+t^e/e, Q=z, so C[P,Q] -> C[t,z] is t^e=e(P-Q^h).
# The generic P-fibre is counted after actual successive blowup substitutions.
local_cases = []
for k in (0, 1):
    for n in (1, 2, 5):
        for h in (1, 2, 4):
            e = n + k + 1
            coordinate = u / t**n
            p = coordinate**h + t**e / e
            q = coordinate
            assert determinant(p, q, t, u) == t**k
            cleared_fibre = sp.cancel(t**(n*h) * (p - 7))
            at_boundary = sp.Poly(cleared_fibre.subs(t, 0), u)
            local_intersection = order_at_zero(at_boundary.as_expr(), u)
            assert local_intersection == h
            resolved_p = sp.cancel(p.subs(u, t**n * z))
            resolved_q = sp.cancel(q.subs(u, t**n * z))
            generic_endpoint_polynomial = sp.Poly(resolved_p.subs(t, 0) - 7, z)
            assert sp.gcd(generic_endpoint_polynomial,
                          generic_endpoint_polynomial.diff()).degree() == 0
            generic_endpoints = generic_endpoint_polynomial.degree()
            assert generic_endpoints == local_intersection
            assert resolved_q == z
            normal_coordinate = sp.cancel(resolved_p - resolved_q**h)
            assert order_at_zero(normal_coordinate, t) == e
            for earlier in range(1, n):
                assert order_at_zero(p.subs(u, t**earlier*z), t) < 0
            local_cases.append({"k": k, "r": n*h, "h": h,
                                "extraction_length": n, "a": 1,
                                "f": 1, "e": e,
                                "generic_P_endpoints": generic_endpoints})
results["rational_full_volume_controls"] = local_cases

# A target coordinate may be constant on a missing prime. This is degree 0,
# not a degree-one contribution. The other output is still a dicritical.
p_constant = t**3 / 3
q_varying = u / t**2
assert determinant(p_constant, q_varying, t, u) == 1
assert p_constant.subs(t, 0) == 0
assert sp.cancel(q_varying.subs(u, t**2*z)) == z
results["constant_coordinate_control"] = {"delta_P": 0, "delta_Q": 1, "e": 3}

# Independent divisor-degree calibration: z -> w=z^f -> P=w^d has fd
# points in a generic fibre. This checks the residue factor without claiming
# this isolated curve calculation is a complete plane Keller source.
residue_cases = []
for f, d in ((2, 3), (3, 2), (2, 4)):
    fibre = sp.Poly(z**(f*d) - 11, z)
    assert sp.gcd(fibre, fibre.diff()).degree() == 0
    assert fibre.degree() == f*d
    residue_cases.append({"f": f, "target_degree": d,
                          "generic_fibre_points": fibre.degree()})
results["residue_degree_calibration_only"] = residue_cases

# Local nodal control, with exactly the required nonnegative parent form
# order. Direct original-chart differentiation and a target implicit equation
# independently determine its normal index after the first blowup.
p_nodal = (u/t)**2 + t**3
q_nodal = (u/t)**3 + u/t + sp.Rational(3, 2)*(u/t)*t**3
local_volume = determinant(p_nodal, q_nodal, t, u)
assert sp.cancel(local_volume - 3*t*(1 + sp.Rational(3, 2)*t**3)) == 0
np = sp.cancel(p_nodal.subs(u, t*z))
nq = sp.cancel(q_nodal.subs(u, t*z))
np0, nq0 = np.subs(t, 0), nq.subs(t, 0)
assert (np0, nq0) == (z**2, z**3 + z)
implicit_pullback = sp.factor(nq**2 - np*(np + 1)**2)
assert order_at_zero(implicit_pullback, t) == 3
assert order_at_zero(determinant(np, nq, t, z), t) == 2
endpoints = sp.Poly(np0 - 7, z)
assert endpoints.degree() == 2
assert sp.gcd(endpoints, endpoints.diff()).degree() == 0
assert sp.gcd(sp.Poly(sp.diff(np0, z), z),
              sp.Poly(sp.diff(nq0, z), z)).degree() == 0
results["nodal_first_blowup"] = {
    "parent_form_order": 1, "new_form_order": 2,
    "generic_P_endpoints": 2, "projection_degrees": [2, 3],
    "normal_index_from_implicit_target": 3,
    "implicit_pullback": str(implicit_pullback),
    "original_polynomial_Keller_source": False,
}

# Deliberately mutate only the mate. P remains regular/nonconstant on the
# first exceptional, whereas a Q-pole gives the forbidden negative form order.
mutated_q = q_nodal + 1/t
mutated_resolved = sp.cancel(mutated_q.subs(u, t*z))
assert order_at_zero(mutated_resolved, t) == -1
mutated_order = order_at_zero(determinant(np, mutated_resolved, t, z), t)
assert mutated_order == -2
assert mutated_order != 2
results["Q_pole_mutation"] = {"Q_order": -1, "form_order": mutated_order,
                               "required_form_order": 2, "rejected": True}

# Recover the E principal part from an actual original polynomial expression,
# including the GI2 repair and the GI4-GI7 free coefficients.
B = x**3*y**2
S = x*(1-B) + (x**2*y)**3*(B-1)**2
K, L, M = sp.symbols("K L M")
original_p = (S**2 - y + sp.Rational(3, 2)*x**4*y*(B-1)**4
              + K*x**3*y*(B-1)**2 - L*x*(B-1)**2
              + M*x**5*y**3*(B-1))
source_chart = {x: (1+t*s)/t**2, y: t**3/(1+t*s)}
E_p = sp.cancel(original_p.subs(source_chart, simultaneous=True))
E_leading = sp.factor(sp.limit(t**2*E_p, t, 0))
assert E_leading == s**2*(s-1)**2
assert [order_at_zero(E_leading.subs(s, u+root), u)
        for root in (0, 1)] == [2, 2]
results["original_polynomial_repaired_E_face"] = {
    "principal_part": str(E_leading), "root_multiplicities": [2, 2],
    "K_L_M_unrestricted_in_check": True,
    "global_Keller_identity_asserted": False,
}

# Recompute fibre orders from the genuine Q54 permutations, independently
# of any lattice formula, and compare with exhaustive exact cap arithmetic.
witness = json.loads((ROOT / "research/autonomous-20260923/"
                      "row8c-two-level-transport-low/witness.json").read_text())
X, Y = witness["X"], witness["Y"]


def act(index, dx, dy):
    for _ in range(dx):
        index = X[index]
    for _ in range(dy):
        index = Y[index]
    return index


def period(start, dx, dy):
    current = start
    for count in range(1, len(X)+1):
        current = act(current, dx, dy)
        if current == start:
            return count
    raise AssertionError("period exceeds number of sheets")


def cap_indices(o):
    # Proved exhaustive: e=o*g, g=gcd(e,4) is in {1,2,4}.
    return [o*g for g in (1, 2, 4) if gcd(o*g, 4) == g]


q54 = []
for label, lo, hi in (("T", 0, 9), ("2", 9, 27), ("3", 27, 54)):
    h1_orders = {period(i, 3, 2) for i in range(lo, hi)}
    h2_orders = {period(i, 2, 3) for i in range(lo, hi)}
    assert len(h1_orders) == 1 and h2_orders == {9}
    o1 = h1_orders.pop()
    q54.append({"torus": label, "h1_order": o1, "h2_order": 9,
                "adjacent_cap_indices": cap_indices(o1)})
assert [record["h1_order"] for record in q54] == [3, 18, 27]
assert 3 not in cap_indices(9)
assert [3 in record["adjacent_cap_indices"] for record in q54] == [True, False, False]
results["Q54_placement_calibration"] = {
    "outer_tori": q54, "Q_cap_indices": cap_indices(9),
    "additional_M3_numerically_allowed_only_at_T_among_neighbours": True,
    "T_leaf_cap_already_marked_requires_actual_source_identification": True,
    "complete_complementary_cover_constructed": False,
}

output = HERE / "check-results.json"
output.write_text(json.dumps(results, indent=2, sort_keys=True) + "\n")
print(json.dumps({"status": results["status"],
                  "rational_controls": len(local_cases),
                  "nodal_index": 3, "pole_mutation_rejected": True,
                  "repaired_E_roots": [0, 1],
                  "Q54_neighbour_fibre_orders": [3, 18, 27],
                  "results": str(output.relative_to(ROOT))}, sort_keys=True))
