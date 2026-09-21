#!/usr/bin/env python3
"""Exact AUTHOR arithmetic/control checks, not a topology or proof oracle.

Specification: two positive cap orders <=12; 0,1,2 inherited orders <=12;
at most two total genuine orders, coprime if there are two. Derive L0 from
the orbifold/determinant identity, keep L0>=5 and integral e_i>=1, and
compute the full matrix from the marked peripheral equations. The finite
range is a calibration only; proof.md supplies the unbounded argument.

Polynomial ring Q[x,t] for the explicit affine control. No denominators or
exceptional branches are cancelled in testing its Jacobian. The local
normal-index interpretation still requires the paper derivation.
"""

from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import gcd, prod
import json
import sys

import sympy as sp


def quadratic(q, v):
    return sum(v[i] * q[i][j] * v[j] for i in range(2) for j in range(2))


def adjunction_violation(q, c, v, genus):
    # Homologically trivial spheres are an explicit exception.
    if v == (0, 0) and genus == 0:
        return False
    return quadratic(q, v) + abs(sum(c[i] * v[i] for i in range(2))) > 2 * genus - 2


def marked_matrix_ok(q, a, D):
    # h expressed independently on T_1 and T_2 must have the transferred
    # coordinates (-a_2 D,-a_1 D). This checks the off-diagonal data too.
    return (
        (a[0] * q[0][0] - 1, a[0] * q[0][1]) == (-a[1] * D, -a[0] * D)
        and (a[1] * q[1][0], a[1] * q[1][1] - 1) == (-a[1] * D, -a[0] * D)
    )


counts = {"tested_patterns": 0, "integral_source_rows": 0,
          "two_regular": 0, "one_exceptional": 0, "two_exceptional": 0}
cap_max = 12
order_lists = [()] + [(a,) for a in range(2, 13)]
order_lists += list(combinations_with_replacement(range(2, 13), 2))
for a1 in range(1, cap_max + 1):
    for a2 in range(1, cap_max + 1):
        for inherited in order_lists:
            genuine = list(inherited) + [a for a in (a1, a2) if a > 1]
            if len(genuine) > 2 or (len(genuine) == 2 and gcd(*genuine) != 1):
                continue
            counts["tested_patterns"] += 1
            D = prod(inherited)
            Pi = a1 * a2 * D
            L0 = Pi * (len(inherited) - sum((F(1, A) for A in inherited), F(0))
                       + F(1, a1) + F(1, a2))
            assert L0.denominator == 1
            e = (F(L0 - 1, a1), F(L0 - 1, a2))
            q = ((F(1 - a2 * D, a1), F(-D)),
                 (F(-D), F(1 - a1 * D, a2)))
            assert marked_matrix_ok(q, (a1, a2), D)
            if a1 > 1 and a2 > 1:
                assert any(q[i][i].denominator != 1 for i in range(2))
                assert any(ei.denominator != 1 for ei in e)
                counts["two_exceptional"] += 1
                continue
            if L0 < 5 or any(ei.denominator != 1 or ei < 1 for ei in e):
                continue
            counts["integral_source_rows"] += 1
            assert all(q[i][i].denominator == 1 for i in range(2))
            c = tuple(1 - ei for ei in e)
            assert all((c[i] - q[i][i]) % 2 == 0 for i in range(2))
            if a1 == a2 == 1:
                counts["two_regular"] += 1
                assert quadratic(q, (1, -1)) == 2
                assert adjunction_violation(q, c, (1, -1), 0)
                orders = genuine + [1] * (2 - len(genuine))
                g = F((orders[0] - 1) * (orders[1] - 1), 2)
                assert g.denominator == 1
                assert adjunction_violation(q, c, (1, 0), g)
                assert adjunction_violation(q, c, (0, 1), g)
            else:
                counts["one_exceptional"] += 1
                i = 0 if a1 > 1 else 1
                A = inherited[0] if inherited else 1
                v = (1, 0) if i == 0 else (0, 1)
                assert q[i][i] + abs(c[i]) == 2 * A - 2
                assert adjunction_violation(q, c, v, 0)

# Literal polynomial control, including both retained critical factors.
x, t, u, v, P0, Q0, y = sp.symbols("x t u v P Q y")
z = t * (x**2 * t**2 - 1)
P = z**2 + x
Q = z**3 + sp.Rational(3, 2) * x * z
J = sp.diff(P, x) * sp.diff(Q, t) - sp.diff(P, t) * sp.diff(Q, x)
assert sp.expand(J - sp.Rational(3, 2) * x * (3 * x**2 * t**2 - 1)) == 0
assert sp.expand(x * z - (x * t) * ((x * t)**2 - 1)) == 0
assert sp.expand(z**3 - 3 * P * z + 2 * Q) == 0
assert sp.expand(sp.diff(z, t) - (3 * x**2 * t**2 - 1)) == 0
assert sp.expand(J - sp.Rational(3, 2) * x) != 0  # deletion mutation
for root in (0, 1, -1):
    assert (3 * y**2 - 1).subs(y, root) != 0

# The actual compactification pairing, with fibre order F_x,F_y,E_0,E_+,E_-.
ambient = sp.Matrix([[0, 1, 0, 0, 0], [1, 0, 0, 0, 0],
                     [0, 0, -1, 0, 0], [0, 0, 0, -1, 0],
                     [0, 0, 0, 0, -1]])
basis = sp.Matrix([[0, 0], [0, 0], [1, 1], [-1, 0], [0, -1]])
boundary = sp.Matrix([[1, 0, 1], [0, 1, 0], [0, 0, -1],
                      [0, 0, -1], [0, 0, -1]])
missing = sp.Matrix([[0, 0], [0, 0], [0, 0], [1, 0], [0, 1]])
q_affine = ((-2, -1), (-1, -2))
assert basis.T * ambient * basis == sp.Matrix(q_affine)
assert basis.T * ambient * boundary == sp.zeros(2, 3)
assert basis.T * ambient * missing == sp.eye(2)
c1_ambient = sp.Matrix([2, 2, -1, -1, -1])
assert basis.T * ambient * c1_ambient == sp.zeros(2, 1)
for vec in ((1, 0), (0, 1), (1, -1)):
    assert quadratic(q_affine, vec) == -2
    assert not adjunction_violation(q_affine, (0, 0), vec, 0)

# Deliberate mathematical mutations. These are expected controls, not a
# claim that the mutated framing or Chern class is realizable by a source.
mutations = {}
q_regular = ((-5, -6), (-6, -5))  # A=2,B=3, L0=19, e_i=18
c_regular = (-17, -17)
assert adjunction_violation(q_regular, c_regular, (1, 0), 1)
mutations["drop_chern_pairing_removes_component_obstruction"] = (
    not adjunction_violation(q_regular, (0, 0), (1, 0), 1))
mutations["annulus_still_detects_zero_chern_mutation"] = (
    adjunction_violation(q_regular, (0, 0), (1, -1), 0))
q_shift = ((-17, -6), (-6, -17))
mutations["subtract_2D_from_framings_removes_selected_obstructions"] = (
    not adjunction_violation(q_shift, c_regular, (1, 0), 1)
    and not adjunction_violation(q_shift, c_regular, (1, -1), 0))
mutations["shifted_framings_fail_actual_marking"] = (
    not marked_matrix_ok(q_shift, (1, 1), 6))
mutations["split_link_fails_actual_marking"] = (
    not marked_matrix_ok(((-5, 0), (0, -5)), (1, 1), 6))
mutations["false_keller_chern_rejects_real_affine_control"] = (
    adjunction_violation(q_affine, (-1, -1), (1, 0), 0))
mutations["zero_framing_rejects_affine_sphere"] = (
    adjunction_violation(((0, -1), (-1, -2)), (0, 0), (1, 0), 0))
mutations["null_homologous_sphere_exception_kept"] = (
    not adjunction_violation(q_affine, (0, 0), (0, 0), 0))
assert all(mutations.values())

print(json.dumps({"status": "PASS", "scope": "author bounded arithmetic/polynomial control only",
                  "python": sys.version.split()[0], "sympy": sp.__version__,
                  "cap_max": cap_max, "inherited_order_max": 12,
                  "counts": counts, "mutations": mutations}, indent=2))
