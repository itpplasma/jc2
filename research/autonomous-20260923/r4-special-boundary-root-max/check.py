#!/usr/bin/env python3
"""Exact behavioral controls for H and the saturated R4 local root.

No full R4 source or original polynomial Keller pair is constructed.
"""

import json
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
z, s, w, x, y = sp.symbols("z s w x y")


def jac(f, g, a, b):
    return sp.cancel(sp.diff(f, a) * sp.diff(g, b)
                     - sp.diff(f, b) * sp.diff(g, a))


def order(f, variable):
    num, den = sp.fraction(sp.cancel(f))

    def po(poly):
        return min(m[0] for m, c in sp.Poly(poly, variable).terms() if c)

    return po(num) - po(den)


p = s**4 + z*s
q = s**6 + sp.Rational(3, 2)*z*s**3 + sp.Rational(3, 8)*z**2
assert jac(p, q, z, s) == -sp.Rational(3, 4)*z**2
implicit = sp.factor(q**2 - p**3)
assert implicit == z**3*(8*s**3 + 9*z)/64
assert order(implicit, z) == 3
assert (p.subs(z, 0), q.subs(z, 0)) == (s**4, s**6)

# Direct generic-fibre solutions, independent of the discrepancy/root formula.
# Every root is nonzero and recovers z=(1-s^4)/s.
generic_fibre = sp.Poly(s**8 - 6*s**4 + 16*s**2 - 3, s)
assert generic_fibre.degree() == 8
assert generic_fibre.eval(0) != 0
assert sp.gcd(generic_fibre, generic_fibre.diff()).degree() == 0
recovered_z = (1 - s**4)/s
assert sp.cancel(p.subs(z, recovered_z) - 1) == 0
mate_fibre = sp.cancel(q.subs(z, recovered_z) - 2)
assert sp.cancel(mate_fibre + generic_fibre.as_expr()/(8*s**2)) == 0

endpoint_counts = []
for polynomial in (p.subs(z, 0) - 7, q.subs(z, 0) - 11):
    fibre = sp.Poly(polynomial, s)
    assert sp.gcd(fibre, fibre.diff()).degree() == 0
    endpoint_counts.append(fibre.degree())
assert endpoint_counts == [4, 6]

pb = sp.cancel(p.subs(s, w/z))
qb = sp.cancel(q.subs(s, w/z))
assert jac(pb, qb, z, w) == -sp.Rational(3, 4)*z
leading = [sp.cancel(z**r * f).subs(z, 0)
           for r, f in ((4, pb), (6, qb))]
assert leading == [w**4, w**6]
assert [order(f, w) for f in leading] == [4, 6]
assert sp.cancel(pb.subs(w, z*s) - p) == 0
assert sp.cancel(qb.subs(w, z*s) - q) == 0

# Exact original rational chart; the omitted axis is a genuine pole.
plane_substitution = {z: 1/x, w: x**3*y}
px = sp.cancel(pb.subs(plane_substitution, simultaneous=True))
qx = sp.cancel(qb.subs(plane_substitution, simultaneous=True))
assert jac(px, qx, x, y) == sp.Rational(3, 4)
assert sp.Poly(px, x, y).total_degree() == 20
assert order(qx, x) == -2
assert sp.diff(px, x).subs(x, 0) == 0
assert sp.diff(px, y).subs(x, 0) == 0

# Remove the retained-line pole: polynomiality is restored, but J is no
# longer a constant. This mutation detects the missing global hypothesis.
polynomial_mate = sp.cancel(qx - sp.Rational(3, 8)/x**2)
sp.Poly(polynomial_mate, x, y)
mutated_jacobian = sp.factor(jac(px, polynomial_mate, x, y))
assert mutated_jacobian != sp.Rational(3, 4)
assert mutated_jacobian == -3*x**13*y**3

# Holomorphic volume and a resolved u pencil do allow a root when its
# actual new prime is vertical. Read index from u=t^3, not the Jacobian.
vertical_u, vertical_v = z**3, w/z
assert jac(vertical_u, vertical_v, z, w) == 3*z
vertical_resolved = [sp.cancel(f.subs(w, z*s))
                     for f in (vertical_u, vertical_v)]
assert vertical_resolved == [z**3, s]
assert order(vertical_resolved[0], z) == 3

# Original plane identity: no missing primes, but the form has a pole.
infinity_u, infinity_v = 1/z, w/z
assert jac(infinity_u, infinity_v, z, w) == -1/z**3
assert sp.cancel(infinity_v.subs(w, z*s)) == s
assert order(infinity_u, z) == -1

results = {
    "status": "PASS",
    "scope": "exact local controls; no complete R4 or polynomial Keller source",
    "cusp_normal_index_from_implicit_equation": 3,
    "cusp_residue_degree": 2,
    "generic_finite_fibre_distinct_points": generic_fibre.degree(),
    "exceptional_generic_endpoint_counts": endpoint_counts,
    "parent_form_order": 1,
    "root_multiplicities": [4, 6],
    "original_rational_jacobian": "3/4",
    "retained_axis_mate_pole_order": 2,
    "pole_removal_mutation_jacobian": str(mutated_jacobian),
    "vertical_control_normal_index": 3,
    "infinity_identity_control_form_order": -3,
}
(HERE / "check-results.json").write_text(
    json.dumps(results, indent=2, sort_keys=True) + "\n")
print(json.dumps(results, sort_keys=True))
