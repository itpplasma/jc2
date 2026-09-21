#!/usr/bin/env python3
"""Finite exact oracle for Theorem RE; no global Keller inference is tested.

The proof uses root interpolation. This oracle computes traces of explicit
multiplication matrices in Q(U,V)[X]/(X^(a+1)+X/U-V/U), including all a+1
field sheets. The chart and denominator tests use the original polynomials.
All expectations are mathematical identities in the accompanying theorem;
no source text, stored receipt, or prior checker is read.
"""

from collections import Counter
import platform

import sympy as sp


U, V, x, y, t, v = sp.symbols("U V x y t v")
counts = Counter()


def equal(lhs, rhs, category):
    residual = sp.cancel(lhs - rhs)
    if residual != 0:
        raise AssertionError((category, lhs, rhs, residual))
    counts[category] += 1


def nonzero(expr, category):
    if sp.cancel(expr) == 0:
        raise AssertionError((category, expr))
    counts[category] += 1


def matrix_trace(a):
    """Trace from the complete companion algebra, without a root selector."""
    n = a + 1
    matrix = sp.zeros(n)
    for j in range(n - 1):
        matrix[j + 1, j] = 1
    matrix[0, n - 1] = V / U
    matrix[1, n - 1] = -1 / U
    identity = sp.eye(n)
    equation = U * matrix**n + matrix - V * identity
    for entry in equation:
        equal(entry, 0, "minimal_equation")
    derivative = identity + (a + 1) * U * matrix**a
    inverse = derivative.inv()
    for entry in derivative * inverse - identity:
        equal(entry, 0, "inverse_matrix")

    low = sp.cancel(sp.trace(matrix ** (a - 1) * inverse))
    middle = sp.cancel(sp.trace(matrix**a * inverse))
    high = sp.cancel(sp.trace(matrix ** (2 * a) * inverse))
    equal(low, 0, "rational_trace")
    equal(middle, 1 / U, "rational_trace")
    equal(high, -1 / U**2, "rational_trace")

    coefficient_u = sp.cancel(U * high)
    coefficient_v = sp.cancel(-U * low)
    equal(coefficient_u, -1 / U, "differential_trace")
    equal(coefficient_v, 0, "differential_trace")
    equal(sp.diff(coefficient_v, U) - sp.diff(coefficient_u, V),
          0, "trace_closed")
    equal(-low, 0, "top_trace")
    equal(sp.trace(matrix**a), -a / U, "scalar_pole")
    equal(sp.trace(identity), a + 1, "retained_sheet_count")

    # Deliberate sign and normal-index mutations must differ from the oracle.
    nonzero(coefficient_u - 1 / U, "rejected_mutation")
    nonzero(coefficient_u + a / U, "rejected_mutation")
    nonzero(sp.trace(identity) - a, "rejected_mutation")

    # Omitting the inverse Jacobian changes the dU coefficient nontrivially.
    wrong_coefficient = U * sp.trace(matrix ** (2 * a))
    nonzero(wrong_coefficient - coefficient_u, "rejected_mutation")


def charts(a):
    p = y
    q = x ** (a + 1) * y + x
    jacobian = sp.diff(p, x) * sp.diff(q, y) - sp.diff(p, y) * sp.diff(q, x)
    derivative = 1 + (a + 1) * x**a * y
    equal(jacobian, -derivative, "jacobian")
    equal(jacobian.subs(y, 0), -1, "retained_etale")
    equal(q.subs(y, 0), x, "retained_sheet_count")

    chart = {x: 1 / t, y: -t**a + t ** (a + 1) * v}
    equal(p.subs(chart, simultaneous=True), t**a * (-1 + t * v), "chart")
    equal(q.subs(chart, simultaneous=True), v, "chart")
    source_dt = sp.diff(1 / t, t)
    source_y = chart[y]
    lambda_dt = sp.cancel(-t ** (-(a - 1)) * source_y * source_dt)
    volume = sp.cancel(source_dt * sp.diff(source_y, v))
    top = sp.cancel(t ** (-(a - 1)) * volume)
    equal(lambda_dt, -1 / t + v, "primitive")
    equal(-sp.diff(lambda_dt, v), top, "exterior_derivative")
    equal(top, -1, "global_regular_top")
    equal(lambda_dt - v, -1 / t, "transition_residue")
    equal(sp.residue(lambda_dt, t, 0), -1, "transition_residue")
    equal(sp.residue(1 / x, x, 0), 1, "retained_residue")

    # Verify the coframe formula by substituting original dP and dQ.
    coframe_u = y * x ** (2 * a) / derivative
    coframe_v = -y * x ** (a - 1) / derivative
    equal(coframe_u * sp.diff(p, x) + coframe_v * sp.diff(q, x),
          -x ** (a - 1) * y, "coframe")
    equal(coframe_u * sp.diff(p, y) + coframe_v * sp.diff(q, y),
          0, "coframe")

    critical_y = -1 / ((a + 1) * x**a)
    equal(derivative.subs(y, critical_y), 0, "critical_divisor")
    nonzero(sp.diff(derivative, y).subs(y, critical_y), "critical_simple")
    nonzero((y * x ** (2 * a)).subs(y, critical_y), "uncancelled_numerator")
    nonzero((-y * x ** (a - 1)).subs(y, critical_y), "uncancelled_numerator")
    nonzero(x ** (a - 1), "uncancelled_top_numerator")
    critical_v = sp.cancel(q.subs(y, critical_y))
    equal((a + 1) ** (a + 1) * critical_y * critical_v**a + a**a,
          0, "critical_image")
    nonzero(critical_y, "critical_disjoint_from_nonproper")
    nonzero(jacobian + 1, "rejected_mutation")

    # Dropping F' would no longer reproduce this polynomial source form.
    wrong_dx = -y * x ** (a - 1) * derivative
    nonzero(wrong_dx + x ** (a - 1) * y, "rejected_mutation")


def positive_and_residue_controls():
    # Identity map: trace is identity and a closed polynomial form is exact.
    h = x**3 * y**2 + x - 7 * y
    dh_x, dh_y = sp.diff(h, x), sp.diff(h, y)
    equal(sp.diff(dh_y, x) - sp.diff(dh_x, y), 0, "identity_control")
    equal(sp.residue(dh_x, x, 0), 0, "identity_control")
    # Laurent exact differentials have no logarithmic residue, including
    # poles and positive powers; this is only a finite sign/derivative check.
    for exponent in range(-9, 10):
        equal(sp.residue(sp.diff(t**exponent, t), t, 0), 0,
              "exact_residue")
    nonzero(sp.residue(1 / t, t, 0), "rejected_mutation")


def main():
    for a in range(2, 9):
        matrix_trace(a)
        charts(a)
    positive_and_residue_controls()
    print("PASS_FINITE_RETAINED_EXTENSION_CONTROL")
    print("Python", platform.python_version(), "SymPy", sp.__version__)
    print("indices: 2 <= a <= 8; exact field: Q(U,V)")
    print("checks:", sum(counts.values()), dict(sorted(counts.items())))
    print("Non-Keller controls only; no source exclusion or independent review.")


if __name__ == "__main__":
    main()
