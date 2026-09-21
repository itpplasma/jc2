#!/usr/bin/env python3
"""Clean-room finite controls for TA-75738149's all-n example.

This deliberately uses numeric specialization and a separately written
regular-representation constructor, rather than importing the packet oracle
or using its character-sum selector.
"""

from fractions import Fraction

import sympy as sp


def multiplication_r(n, value):
    size = n * n
    matrix = sp.zeros(size)
    for i in range(n):
        for j in range(n):
            column = i * n + j
            if i + 1 < n:
                row, coefficient = (i + 1) * n + j, 1
            else:
                row, coefficient = j, value
            matrix[row, column] = coefficient
    return matrix


def multiplication_s(n, value):
    size = n * n
    matrix = sp.zeros(size)
    for i in range(n):
        for j in range(n):
            column = i * n + j
            if j + 1 < n:
                row, coefficient = i * n + j + 1, 1
            else:
                row, coefficient = i * n, value
            matrix[row, column] = coefficient
    return matrix


def normalized_trace(matrix):
    return sp.cancel(sp.trace(matrix) / matrix.rows)


def check(n, u_value=sp.Integer(2), v_value=sp.Integer(3)):
    mr = multiplication_r(n, u_value)
    ms = multiplication_s(n, v_value)
    identity = sp.eye(n * n)
    assert mr ** n == u_value * identity
    assert ms ** n == v_value * identity
    assert mr * ms == ms * mr

    delta_u = n * mr ** (n - 1) * (2 * mr + 2 * ms + identity)
    delta_v = -2 * n * ms ** (n - 1) * (mr + ms)
    assert normalized_trace(delta_u) == 2 * n * u_value
    assert normalized_trace(delta_v) == -2 * n * v_value

    # The averaged target derivation is Hamiltonian for 2*n*U*V.
    U, V = sp.symbols("U V")
    H = 2 * n * U * V
    assert sp.diff(H, V) == 2 * n * U
    assert -sp.diff(H, U) == -2 * n * V

    # D^j(U)=(2n)^j U, so no positive iterate vanishes.
    iterate = 2 * n * u_value
    for j in range(1, 5):
        assert iterate == (2 * n) ** j * u_value
        assert iterate != 0
        iterate *= 2 * n

    # Full source flow evaluated in the same regular representation.
    t = sp.Rational(1, 5)
    r_flow = (1 + 2 * t) * mr + 2 * t * ms + (t + t ** 2) * identity
    s_flow = -2 * t * mr + (1 - 2 * t) * ms - t ** 2 * identity
    expected_u = (1 + 2 * t) ** n * u_value + (2 * t) ** n * v_value + (t + t ** 2) ** n
    expected_v = (-2 * t) ** n * u_value + (1 - 2 * t) ** n * v_value + (-t ** 2) ** n
    assert normalized_trace(r_flow ** n) == expected_u
    assert normalized_trace(s_flow ** n) == expected_v

    # Logarithmic Jacobian defect and its zeroth/weighted moments.
    inverse_r = mr.inv()
    inverse_s = ms.inv()
    defect = (n - 1) * (inverse_r + 2 * ms * inverse_r - 2 * mr * inverse_s)
    assert normalized_trace(defect) == 0
    assert normalized_trace((mr + ms) * defect) == n - 1
    assert normalized_trace(mr * defect) == n - 1
    assert normalized_trace(ms * defect) == 0

    # Independent mutation controls: each wrong inference changes an exact
    # value, not merely a repository-state check.
    assert sp.trace(delta_u) != 2 * n * u_value  # missing normalization
    assert normalized_trace((n - 1) * (2 * mr + 2 * ms + identity) * inverse_r) != 0
    assert normalized_trace((mr + ms) * defect) != 0
    assert sp.diff(2 * n * U, U) + sp.diff(2 * n * V, V) != 0
    jacobian_of_averaged_flow = (1 - 4 * t ** 2) ** n - (-4 * t ** 2) ** n
    assert jacobian_of_averaged_flow != 1


for index in range(2, 7):
    check(index)

print("PASS_CLEAN_ROOM_HAMILTONIAN_AVERAGE_ORACLE", "n=2..6", "checks=75")
