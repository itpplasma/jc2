#!/usr/bin/env python3
"""Finite exact checks of the paper's NON-Keller controls, not of JC2.

Independent characterizations within this author checker:
  * quotient multiplication matrices versus the paper's Newton/norm formula;
  * direct polynomial integration and Laurent coefficients versus the
    all-index beta-integral residue formula.
No repository-state comparison is used as a mathematical test.
"""

import json
import platform
from collections import Counter
from math import factorial

import sympy as sp


x, y, U, V, u, v, z, T = sp.symbols("x y U V u v z T")
counts = Counter()
mutations = []
moments = {}


def eq(lhs, rhs, category):
    difference = sp.cancel(sp.expand(lhs - rhs))
    if difference != 0:
        raise AssertionError((category, lhs, rhs, difference))
    counts[category] += 1


def reject(lhs, rhs, name):
    if sp.cancel(sp.expand(lhs - rhs)) == 0:
        raise AssertionError(("mutation survived", name))
    mutations.append(name)


def multiplication_matrix(a):
    """Multiply by T on K[T]/(T^(a+1)+T/U-V/U), in its power basis."""
    n = a + 1
    modulus = sp.Poly(T**n + T / U - V / U, T, domain=sp.QQ.frac_field(U, V))
    columns = []
    for j in range(n):
        remainder = sp.rem(sp.Poly(T ** (j + 1), T, domain=modulus.domain), modulus)
        columns.append(sp.Matrix([remainder.nth(i) for i in range(n)]))
    return sp.Matrix.hstack(*columns)


def jacobian(p, q, first, second):
    return sp.diff(p, first) * sp.diff(q, second) - sp.diff(p, second) * sp.diff(q, first)


for a in range(2, 9):
    p, q = y, x ** (a + 1) * y + x
    y_boundary = -u**a + u ** (a + 1) * v
    substitution = {x: 1 / u, y: y_boundary}
    source_jacobian = jacobian(p, q, x, y)
    eq(source_jacobian, -1 - (a + 1) * x**a * y, "source_jacobian")
    eq(source_jacobian.subs(y, 0), -1, "retained_etaleness")
    eq(q.subs(substitution), v, "chart_gluing")
    eq(p.subs(substitution), y_boundary, "chart_gluing")
    volume = jacobian(1 / u, y_boundary, u, v)
    eq(volume, -u ** (a - 1), "volume")
    primitive_du = sp.expand(y_boundary / u**2)
    eq(-sp.diff(primitive_du, v), volume, "regular_primitive")
    eq(jacobian(y_boundary, v, u, v), source_jacobian.subs(substitution) * volume, "chain_rule")
    eq(sp.expand(source_jacobian.subs(substitution)).subs(u, 0), a, "boundary_jacobian_unit")

    critical_y = -1 / ((a + 1) * x**a)
    critical_v = sp.cancel(q.subs(y, critical_y))
    eq(critical_v, sp.Rational(a, a + 1) * x, "critical_parametrization")
    eq((a + 1) ** (a + 1) * critical_y * critical_v**a + a**a, 0, "critical_image")
    eq(sp.diff(U * T ** (a + 1) + T - V, T).subs({T: x, U: critical_y}), 0, "critical_root")

    matrix = multiplication_matrix(a)
    power = sp.eye(a + 1)
    for j in range(1, a + 2):
        power = power * matrix
        expected = 0 if j < a else (-a / U if j == a else (a + 1) * V / U)
        eq(sp.trace(power), expected, "full_trace")
    eq(sp.trace(U**a * sp.eye(a + 1)), (a + 1) * U**a, "regular_coordinate_trace")
    if a <= 5:
        eq((sp.eye(a + 1) - z * matrix).det(), 1 + z**a / U - V * z ** (a + 1) / U, "norm")
        for N in range(1, 4):
            sheared = U * sp.eye(a + 1) + matrix**N
            trace_scaled = sp.cancel(U**N * sp.trace(sheared**a))
            eq(sp.limit(trace_scaled, U, 0), a * (-1) ** N, "source_shear_leading_term")

    # An exact positive Keller control, with no missing boundary:
    # (P,Q)=(y,x+y^2), inverse (V-U^2,U).
    eq(jacobian(y, x + y**2, x, y), -1, "positive_keller_control")
    eq((V - U**2).subs({U: y, V: x + y**2}, simultaneous=True), x, "positive_keller_control")


for a in range(2, 7):
    target_v = x ** (a + 1) * y + x
    substitution = {x: 1 / u, y: -u**a + u ** (a + 1) * v}
    for i in range(3):
        for j in range(a * (i + 1) + 2):
            # Integrate independently on the ORIGINAL polynomial plane.
            integrand = sp.expand(y**i * target_v**j)
            primitive = sp.integrate(integrand, y)
            eq(sp.diff(primitive, y), integrand, "primitive_oracle")
            # alpha=-primitive dx; dx=-u^-2 du.
            actual = sp.expand(primitive.subs(substitution) / u**2).coeff(u, -1)
            moments[a, i, j] = actual
            expected = (
                sp.Rational((-1) ** (i + 1) * factorial(i) * factorial(j), factorial(i + j + 1))
                if j == a * (i + 1) - 1
                else 0
            )
            eq(actual, expected, "moment_residue")


# Deliberate false claims; each is checked against a mathematical oracle.
m2 = multiplication_matrix(2)
reject(sp.trace(m2**2), 2 / U, "wrong trace sign")
reject(sp.trace(m2), -1 / U, "lower detecting exponent")
reject(sp.trace(m2**2), -3 / U, "use field degree instead of normal index")
reject(jacobian(y, x**3 * y + x, x, y), -1, "erase interior critical divisor")
reject(jacobian(-u**2 + u**3 * v, v, u, v), -2 * u, "erase interior factor from finite-map Jacobian")
reject(moments[2, 0, 1], 0, "unweighted exactness implies every weighted moment vanishes")
reject(moments[2, 0, 1], sp.Rational(-1, 3), "wrong first moment coefficient")
trace_two = sp.trace(m2**2)
reject(sp.residue(trace_two.subs(U, u), u, 0), 0, "erase finite trace residue")
reject(sp.residue(-trace_two.subs(U, 1 / u) / u**2, u, 0), 0, "erase target infinity residue")

print(json.dumps({
    "status": "PASS_FINITE_NON_KELLER_CONTROLS_ONLY",
    "python": platform.python_version(),
    "sympy": sp.__version__,
    "assertions": sum(counts.values()),
    "counts": dict(sorted(counts.items())),
    "mutation_controls": len(mutations),
    "mutations_rejected": mutations,
    "scope": {
        "traces_and_charts": "a=2,...,8",
        "norm_and_shears": "a=2,...,5; N=1,2,3",
        "moments": "a=2,...,6; i=0,1,2; 0<=j<=a(i+1)+1",
        "non_claims": "No actual Keller trace-regularity proof, universal source realization, independent proof review, or JC2 result."
    }
}, indent=2))
