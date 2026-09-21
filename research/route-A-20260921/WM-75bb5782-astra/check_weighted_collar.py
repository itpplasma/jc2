#!/usr/bin/env python3
"""Finite exact oracle for the weighted-Jacobian collar boundary.

The all-index proof uses residues and Kummer characters. This checker
reconstructs source derivatives and uses multiplication matrices for trace.
It does not instantiate or certify a hypothetical polynomial Keller source.
"""

import json
import platform
from collections import Counter

import sympy as sp


counts = Counter()


def require(kind, condition):
    if not bool(condition):
        raise AssertionError(kind)
    counts[kind] += 1


def equal(left, right):
    return sp.cancel(left - right) == 0


x, y, t, Z, U, V = sp.symbols("x y t Z U V")
kap = sp.Symbol("kappa", nonzero=True)


def jacobian(p, q):
    return sp.expand(sp.diff(p, x) * sp.diff(q, y) - sp.diff(p, y) * sp.diff(q, x))


for a in range(2, 8):
    matrix = sp.zeros(a)
    for j in range(a - 1):
        matrix[j + 1, j] = 1
    matrix[0, a - 1] = U
    powers = {0: sp.eye(a)}

    def trace_laurent(expression):
        result = sp.zeros(a)
        for term in sp.expand(expression.subs(Z, -a * V / kap)).as_ordered_terms():
            exponent = sp.sympify(term.as_powers_dict().get(t, 0))
            if not exponent.is_Integer:
                raise AssertionError("not a Laurent polynomial in the declared collar")
            exponent = int(exponent)
            coefficient = sp.cancel(term / t**exponent)
            if t in coefficient.free_symbols:
                raise AssertionError("coefficient still depends on t")
            if exponent not in powers:
                powers[exponent] = matrix**exponent
            result += coefficient * powers[exponent]
        return sp.cancel(sp.trace(result))

    require("finite_normalization", matrix**a == U * sp.eye(a))
    require("differential_trace", equal(trace_laurent(1 / (a * t**a)), 1 / U))
    require("mutation_ramification_residue_factor", not equal(trace_laurent(1 / (a * t**a)), a / U))

    for m in range(2, a + 1):
        coeff = {j: (sp.Integer(0) if j < m else
                     sp.Symbol(f"c{j}", nonzero=True) if j == m else sp.Symbol(f"c{j}"))
                 for j in range(2, a + 1)}
        g = sum(coeff[j] * t**j for j in coeff)
        z_source = x ** (a + 1) * y - sum(coeff[j] * x ** (a + 1 - j) for j in coeff)
        p, q = x ** (-a), -kap * z_source / a
        source_jac = sp.cancel(jacobian(p, q))
        require("pointwise_keller_on_localization", equal(source_jac, kap))
        require("all_weighted_defects_zero", equal(sp.diff(source_jac, x) / source_jac, 0))
        require("source_not_whole_plane", sp.denom(p) == x**a)

        substitution = {x: 1 / t, y: g + t ** (a + 1) * Z}
        require("exact_collar", equal(z_source.subs(substitution, simultaneous=True), Z))
        require("finite_map_chart", equal(p.subs(substitution, simultaneous=True), t**a))
        require("finite_map_chart", equal(q.subs(substitution, simultaneous=True), -kap * Z / a))

        for r in range(a):
            weight = x ** (r + 1) / (r + 1)
            coefficient_u = -weight * sp.diff(q, x)
            coefficient_v = weight * sp.diff(p, x)
            tu = trace_laurent(coefficient_u.subs(substitution, simultaneous=True))
            tv = trace_laurent(coefficient_v.subs(substitution, simultaneous=True))
            scalar = trace_laurent(t ** (-r))
            require("weighted_divergence", equal(sp.diff(tv, U) - sp.diff(tu, V), scalar))
            H = U if r == 0 else sp.Integer(0)
            tv -= a * H
            require("centered_closed_form", equal(sp.diff(tv, U) - sp.diff(tu, V), 0))
            if r == 0:
                require("lower_polynomial_exact", equal(tu, -a * (a + 1) * V))
                require("lower_polynomial_exact", equal(tv, -a * (a + 1) * U))
            else:
                require("scalar_trace", equal(scalar, 0))
                require("matrix_logarithmic_trace", equal(tu, kap * coeff.get(r + 1, 0) / U))
                require("matrix_logarithmic_trace", equal(tv, 0))
            if r < m - 1:
                require("lower_weight_residue", equal(sp.residue(tu, U, 0), 0))
                require("codifferent_threshold", m - a - r - 1 >= -(a - 1))
            if r == m - 1:
                require("first_weight_residue", equal(sp.residue(tu, U, 0), kap * coeff[m]))
                require("codifferent_threshold", m - a - r - 1 == -a)
                correction = trace_laurent(-kap * coeff[m] / (a * t**a))
                require("localized_trace_zero_primitive", equal(tu + correction, 0))
                require("mutation_regular_correction", not equal(tu, 0))

            # New and SF primitives differ by this actual polynomial exact form.
            primitive = kap * x ** (r + 1) * y / (r + 1)
            require("primitive_comparison", equal(sp.diff(primitive, x), kap * x**r * y))
            require("primitive_comparison", equal(sp.diff(primitive, y), kap * weight))

        require("last_coordinate_trace", equal(trace_laurent(t**(-a)), a / U))
        require("mutation_delete_normalization_factor", not equal(jacobian(p, a * q), kap))
        require("mutation_polynomial_replace_P", not equal(jacobian(x**a, q), kap))
        require("localized_correction_not_polynomial", sp.denom(kap * coeff[m] / x) == x)

    # Source translation preserves S0 at m=a but is not LND on its t-coordinate.
    iterate = t
    for j in range(1, 6):
        iterate = sp.expand(-t**2 * sp.diff(iterate, t))
        require("localized_normalizer_not_lnd", equal(iterate, (-1)**j * sp.factorial(j) * t**(j + 1)))

print(json.dumps({
    "status": "PASS_FINITE_WEIGHTED_COLLAR_CONTROL",
    "python": platform.python_version(),
    "sympy": sp.__version__,
    "range": "2<=m<=a<=7; symbolic nonzero c_m and arbitrary higher c_j",
    "counts": dict(sorted(counts.items())),
    "total": sum(counts.values()),
    "scope": "matrix traces and rational/localized controls; written proof covers all indices",
    "not_checked": ["actual-source existence", "global polynomial extension", "Keller exclusion", "JC2"],
}, sort_keys=True, indent=2))
