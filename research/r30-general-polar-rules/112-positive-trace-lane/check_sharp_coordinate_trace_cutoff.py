#!/usr/bin/env python3
"""Exact independent check for the sharp coordinate-trace cutoff control.

For F_N=(x*y,y**N), this uses multiplication matrices in
QQ(c,d)[y]/(y**N-d), not the R27 residue/shape-basis code.  A separate
Laurent-residue calculation checks the endpoint finite pole.
This is a scoped negative control, not a Keller-pair test.
"""

import sympy as sp


def assert_zero(expr, label):
    if isinstance(expr, sp.MatrixBase):
        got = expr.applyfunc(lambda entry: sp.factor(sp.cancel(entry)))
        is_zero = all(entry == 0 for entry in got)
    else:
        got = sp.factor(sp.cancel(expr))
        is_zero = got == 0
    if not is_zero:
        raise AssertionError(f"{label}: {got}")


def multiplication_by_y(n, d):
    """Matrix of y on basis 1,y,...,y^(n-1), with columns as images."""
    mat = sp.zeros(n)
    for j in range(n - 1):
        mat[j + 1, j] = 1
    mat[0, n - 1] = d
    return mat


def check_matrix_traces(n):
    c, d, x, y = sp.symbols("c d x y")
    Y = multiplication_by_y(n, d)
    X = sp.cancel(c / d) * (Y ** (n - 1))
    eye = sp.eye(n)

    # Exact quotient-algebra relations and the plane Jacobian.
    assert_zero(Y ** n - d * eye, f"y^{n}=d, N={n}")
    assert_zero(X * Y - c * eye, f"xy=c, N={n}")
    jac = sp.det(sp.Matrix([[sp.diff(x * y, x), sp.diff(x * y, y)],
                            [sp.diff(y ** n, x), sp.diff(y ** n, y)]]))
    assert_zero(jac - n * y ** n, f"Jacobian, N={n}")

    for k in range(1, n):
        assert_zero(sp.trace(X ** k), f"Tr(x^{k}) below cutoff, N={n}")
        assert_zero(sp.trace(Y ** k), f"Tr(y^{k}) below cutoff, N={n}")
    assert_zero(sp.trace(X ** n) - n * c ** n / d,
                f"Tr(x^{n}) endpoint, N={n}")
    assert_zero(sp.trace(Y ** n) - n * d,
                f"Tr(y^{n}) endpoint, N={n}")


def check_escape_residues(n):
    """The unique finite escape y=0 supplies the endpoint x^n pole."""
    c, d, t = sp.symbols("c d t")
    q_derivative = n * t ** (n - 1)
    for k in range(1, n):
        omega = c ** k * t ** (-k) * q_derivative / (t ** n - d)
        assert_zero(sp.residue(omega, t, 0),
                    f"lower x^{k} finite residue, N={n}")
    endpoint = c ** n * t ** (-n) * q_derivative / (t ** n - d)
    assert_zero(sp.residue(endpoint, t, 0) + n * c ** n / d,
                f"endpoint x^{n} finite residue, N={n}")


def main():
    for n in range(2, 9):
        check_matrix_traces(n)
        check_escape_residues(n)
    print("sharp coordinate-trace cutoff: PASS; N=2,...,8")


if __name__ == "__main__":
    main()
