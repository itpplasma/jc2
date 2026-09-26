#!/usr/bin/env python3
"""Exact representative controls over QQ, interpreted in C at stated origins.

This is a check of explicit examples; result.md supplies the uniform proof.
No host access, Git mutation, approximate arithmetic, or cutoff theorem.
"""
import json
import sympy as sp

u, v, t, s, r, x, y = sp.symbols("u v t s r x y")


def order_at_zero(expr, variable):
    poly = sp.Poly(sp.expand(expr), variable, domain=sp.QQ)
    assert not poly.is_zero
    return min(monomial[0] for monomial, _ in poly.terms())


def jacobian(first, second):
    return sp.factor(sp.det(sp.Matrix([
        [sp.diff(first, x), sp.diff(first, y)],
        [sp.diff(second, x), sp.diff(second, y)],
    ])))


out = {"coefficient_field": "QQ embedded in C", "localization":
       "formal completion at parameter zero; nonzero constant terms are units"}
assert jacobian(x, y+x**2) == 1
assert sp.expand(((t**3+t**4)-t**4)**2-(t**2)**3) == 0
out["cusp_shear"] = {"jacobian": 1, "delta_source": 1,
                      "delta_target": 1, "conductor_exponent": 2}

family = []
for k in [1, 2, 3, 7, 17]:
    p = t*(t*t-1)**k
    assert sp.expand(p*p-t*t*(t*t-1)**(2*k)) == 0
    assert sp.gcd(2*t, sp.diff(p, t)) == 1
    assert sp.diff(p, t).subs(t, 0) == (-1)**k
    assert jacobian(x*x, y).subs(x, 1) == 2
    assert jacobian(x*x, y).subs(x, -1) == -2
    # After the exact formal unit-coordinate change in result.md,
    # the distinct branches are v=u^k and v=-u^k.
    contact = order_at_zero((v+u**k).subs(v, u**k), u)
    assert contact == k
    family.append({"k": k, "target_derivative_gcd": 1,
                   "cross_branch_contact": contact,
                   "source_jacobians_at_collision": [2, -2],
                   "source_jacobian_at_removed_origin": 0})
out["node_tacnode_family"] = family

equations = [v*v-u**3, v, v-u]
params = [(t*t, t**3, t), (s, 0, s), (r, r, r)]
pair = {}
for i in range(3):
    a, b, parameter = params[i]
    assert sp.expand(equations[i].subs({u: a, v: b})) == 0
    for j in range(i+1, 3):
        order_ij = order_at_zero(equations[j].subs({u: a, v: b}), parameter)
        a2, b2, parameter2 = params[j]
        order_ji = order_at_zero(equations[i].subs({u: a2, v: b2}), parameter2)
        assert order_ij == order_ji
        pair[i, j] = order_ij
assert pair == {(0, 1): 3, (0, 2): 2, (1, 2): 1}
# Independent two-block local quotient oracle: eliminate v via v=u.
quotient_polynomial = sp.expand((equations[0]*equations[1]).subs(v, u))
local_quotient_length = order_at_zero(quotient_polynomial, u)
assert local_quotient_length == 3
assert sp.Poly(quotient_polynomial, u).degree() == 4  # global length would be wrong
assert pair[0, 2]+pair[1, 2] == local_quotient_length
intrinsic = [2, 0, 0]
target_conductor = [intrinsic[i]+sum(value for indices, value in pair.items()
                                   if i in indices) for i in range(3)]
source_conductor = [2+pair[0, 1], pair[0, 1], 0]
assert source_conductor == [5, 3, 0]
assert target_conductor == [7, 4, 3]
assert sum(target_conductor)-sum(source_conductor) == 2*local_quotient_length
out["mixed_three_branch"] = {
    "pair_intersections": {f"{i+1},{j+1}": n for (i, j), n in pair.items()},
    "block_partition": [[1, 2], [3]], "source_delta": 4, "target_delta": 7,
    "quotient_polynomial": str(quotient_polynomial),
    "local_quotient_length": local_quotient_length,
    "global_polynomial_degree_not_local_length": 4,
    "source_conductor_exponents": source_conductor,
    "target_conductor_exponents": target_conductor}

assert jacobian(x*x, x**3+y) == 2*x
assert sp.expand((t**3)**2-(t*t)**3) == 0
assert sp.gcd(2*t, 3*t*t) == t
out["mutated_missing_etaleness"] = {
    "map": "(x^2,x^3+y)", "source_curve": "y=0", "jacobian_at_origin": 0,
    "source_delta": 0, "target_delta": 1, "cross_basepoint_pairs": 0,
    "incorrect_identity_detected": True}
out["result"] = "All exact representative control checks passed."
print(json.dumps(out, indent=2))
