#!/usr/bin/env python3
"""Exact finite oracle for the all-index Hamiltonian-average control.

The proof uses character averaging. This oracle instead constructs the
regular representation of Q[r,s]/(r^n-U,s^n-V), with no root-of-unity code.
It verifies controls, not a source-forcing theorem or universal JC2.
"""

import json
import platform
from collections import Counter

import sympy as sp


counts = Counter()


def require(category, condition):
    if not bool(condition):
        raise AssertionError(category)
    counts[category] += 1


def equal(lhs, rhs):
    return sp.cancel(lhs - rhs) == 0


def companion(n, value):
    result = sp.zeros(n)
    for j in range(n - 1):
        result[j + 1, j] = 1
    result[0, n - 1] = value
    return result


def mean(matrix):
    return sp.trace(matrix) / matrix.rows


r, s, U, V, t = sp.symbols("r s U V t")
k, h = r + s, s + (r + s) ** 2
dr, ds = 2 * (r + s) + 1, -2 * (r + s)


def delta(polynomial):
    return sp.expand(dr * sp.diff(polynomial, r) + ds * sp.diff(polynomial, s))


require("source_coordinates", equal(delta(k), 1))
require("source_coordinates", equal(delta(h), 0))
require("source_coordinates", equal(sp.det(sp.Matrix([[sp.diff(k, r), sp.diff(k, s)],
                                                      [sp.diff(h, r), sp.diff(h, s)]])), 1))
for coordinate in (r, s):
    require("source_lnd", equal(delta(delta(delta(coordinate))), 0))
require("source_divergence", equal(sp.diff(dr, r) + sp.diff(ds, s), 0))

rt, st = r + (2 * k + 1) * t + t**2, s - 2 * k * t - t**2
require("source_flow", equal(rt + st, k + t))
require("source_flow", equal(st + (rt + st) ** 2, h))
require("source_flow", equal(sp.det(sp.Matrix([[sp.diff(rt, r), sp.diff(rt, s)],
                                                [sp.diff(st, r), sp.diff(st, s)]])), 1))

for n in range(2, 8):
    mr = sp.kronecker_product(companion(n, U), sp.eye(n))
    ms = sp.kronecker_product(sp.eye(n), companion(n, V))
    ident = sp.eye(n * n)
    require("finite_rank", mr.rows == n * n)
    require("finite_relation", mr**n == U * ident)
    require("finite_relation", ms**n == V * ident)

    dU_matrix = n * mr ** (n - 1) * (2 * mr + 2 * ms + ident)
    dV_matrix = n * ms ** (n - 1) * (-2 * mr - 2 * ms)
    require("matrix_trace_field", equal(mean(dU_matrix), 2 * n * U))
    require("matrix_trace_field", equal(mean(dV_matrix), -2 * n * V))
    require("target_hamiltonian", equal(sp.diff(2 * n * U * V, V), mean(dU_matrix)))
    require("target_hamiltonian", equal(-sp.diff(2 * n * U * V, U), mean(dV_matrix)))

    power = U
    for j in range(1, 7):
        power = sp.expand(2 * n * U * sp.diff(power, U) - 2 * n * V * sp.diff(power, V))
        require("non_nilpotence", equal(power, (2 * n) ** j * U) and power != 0)

    jacobian = sp.diff(r**n, r) * sp.diff(s**n, s)
    defect = sp.cancel(delta(jacobian) / jacobian)
    require("jacobian_defect", equal(defect, (n - 1) * (1 / r + 2 * s / r - 2 * r / s)))
    branch_divergence = (sp.diff(delta(r**n), r) / (n * r ** (n - 1))
                         + sp.diff(delta(s**n), s) / (n * s ** (n - 1)))
    require("branch_volume_identity", equal(branch_divergence, defect))
    inv_r, inv_s = mr ** (n - 1) / U, ms ** (n - 1) / V
    c_matrix = (n - 1) * (inv_r + 2 * ms * inv_r - 2 * mr * inv_s)
    require("defect_zeroth_moment", equal(mean(c_matrix), 0))
    require("defect_weighted_moment", equal(mean(mr * c_matrix), n - 1))
    require("defect_weighted_moment", equal(mean(ms * c_matrix), 0))
    require("defect_weighted_moment", equal(mean((mr + ms) * c_matrix), n - 1))

    # Independently multiply exact rational matrices for the complete flow.
    for uv, vv, tv in [(2, 3, sp.Rational(1, 3)), (3, 5, sp.Rational(-1, 4))]:
        mrr, mss = mr.subs(U, uv), ms.subs(V, vv)
        rflow = (1 + 2 * tv) * mrr + 2 * tv * mss + (tv + tv**2) * ident
        sflow = -2 * tv * mrr + (1 - 2 * tv) * mss - tv**2 * ident
        expected_u = (1 + 2 * tv) ** n * uv + (2 * tv) ** n * vv + (tv + tv**2) ** n
        expected_v = (-2 * tv) ** n * uv + (1 - 2 * tv) ** n * vv + (-tv**2) ** n
        require("matrix_trace_flow", equal(mean(rflow**n), expected_u))
        require("matrix_trace_flow", equal(mean(sflow**n), expected_v))

    phi_u = (1 + 2 * t) ** n * U + (2 * t) ** n * V + (t + t**2) ** n
    phi_v = (-2 * t) ** n * U + (1 - 2 * t) ** n * V + (-t**2) ** n
    phi_jac = sp.det(sp.Matrix([[sp.diff(phi_u, U), sp.diff(phi_u, V)],
                               [sp.diff(phi_v, U), sp.diff(phi_v, V)]]))
    require("averaged_flow_not_action", equal(phi_jac, (1 - 4 * t**2) ** n - (-4 * t**2) ** n))
    require("averaged_flow_not_action", equal(sp.expand(phi_jac).coeff(t, 2), -4 * n))

    # Explicit unsafe mutations; each is rejected by a different oracle.
    require("mutation_unscaled_trace", not equal(sp.trace(dU_matrix), 2 * n * U))
    require("mutation_drop_critical_factor", not equal(defect, (n - 1) * dr / r))
    require("mutation_zero_source_defect", not equal(mean((mr + ms) * c_matrix), 0))
    require("mutation_hamiltonian_sign", not equal(sp.diff(2 * n * U, U) + sp.diff(2 * n * V, V), 0))
    require("mutation_average_is_flow", not equal(sp.expand(phi_u).coeff(t, 2), 2 * n**2 * U))

# n=1 is the positive automorphism control; do not apply the n>=2 selector.
require("automorphism_control", equal(delta(r), dr))
require("automorphism_control", equal(delta(s), ds))
require("automorphism_control", equal(delta(delta(delta(r))), 0))
require("automorphism_control", equal(delta(sp.Integer(1)), 0))

print(json.dumps({
    "status": "PASS_FINITE_HAMILTONIAN_AVERAGE_CONTROL",
    "python": platform.python_version(),
    "sympy": sp.__version__,
    "indices": [2, 7],
    "counts": dict(sorted(counts.items())),
    "total": sum(counts.values()),
    "scope": "finite exact oracle and mutations; all-index result is the written proof",
    "not_checked": ["actual Keller exclusion", "trace regularity", "target descent", "JC2"],
}, sort_keys=True, indent=2))
