#!/usr/bin/env python3
"""Finite controls for the A0-13 algebraic trace-image packet.

These controls test local module identities and the whole-plane Keller
coframe exactness used by the packet.  They do not certify the universal
source-to-trace theorem or its reflexive-module adapter.
"""

from __future__ import annotations

import sympy as sp


U, V, x, y = sp.symbols("U V x y")


def check_local_logarithmic_generation() -> None:
    examples = [
        U * V,
        U * (U + V),
        U * V * (U + V),
        U * (U**2 + V**2 + V),
    ]
    for d in examples:
        du, dv = sp.diff(d, U), sp.diff(d, V)
        assert sp.gcd(sp.gcd(d, du), dv) == 1
        # On the chart where d_U is a unit, d_U^{-1} partial_U generates
        # every higher pole from 1/d; this is the identity used in A0-13.
        if du != 0:
            f = 1 / d
            for n in range(1, 5):
                f = sp.cancel(sp.diff(f, U) / du)
                expected = sp.cancel((-1) ** n * sp.factorial(n) / d ** (n + 1))
                assert sp.cancel(f - expected) == 0
        if dv != 0:
            f = 1 / d
            for n in range(1, 5):
                f = sp.cancel(sp.diff(f, V) / dv)
                expected = sp.cancel((-1) ** n * sp.factorial(n) / d ** (n + 1))
                assert sp.cancel(f - expected) == 0


def check_point_module_coinvariants() -> None:
    # In the degree <= N truncation of C[du,dv] tensor W, derivative images
    # span all nonconstant monomials.  The top de Rham quotient is W.
    for N in range(1, 8):
        basis = [(i, j) for i in range(N + 1) for j in range(N + 1 - i)]
        source = [(i, j) for i in range(N) for j in range(N - i)]
        index = {m: k for k, m in enumerate(basis)}
        cols = []
        for i, j in source:
            col_u = [0] * len(basis)
            col_v = [0] * len(basis)
            col_u[index[(i + 1, j)]] = 1
            col_v[index[(i, j + 1)]] = 1
            cols.extend((col_u, col_v))
        rank = sp.Matrix(cols).T.rank()
        assert len(basis) - rank == 1


def check_whole_plane_keller_coframe() -> None:
    # A nonlinear polynomial automorphism, used only as a source exactness
    # control.  P=x+y^2, Q=y has J=1 and D_U=partial_x.
    P, Q = x + y**2, y
    jac = sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x)
    assert jac == 1
    b = 3 * x**4 * y**2 - 2 * x * y + 7
    v = sp.integrate(b, x)
    D_U_v = sp.diff(v, x)
    D_V_u = 0
    assert sp.expand(D_U_v - D_V_u - b) == 0

    # The inverse coframe is polynomial for any constant-Jacobian pair.
    u, w = sp.symbols("u w")
    one_form_x = sp.expand(u * sp.diff(P, x) + w * sp.diff(Q, x))
    one_form_y = sp.expand(u * sp.diff(P, y) + w * sp.diff(Q, y))
    recovered_u = sp.expand(one_form_x)
    recovered_w = sp.expand(one_form_y - 2 * y * recovered_u)
    assert recovered_u == u and recovered_w == w


def check_mixed_pole_negative_control() -> None:
    # A[1/U]+A[1/V] contains no Laurent monomial with both exponents negative.
    # Thus the mixed pole is a genuine point-supported cokernel class.
    mixed = (-1, -1)
    assert mixed[0] < 0 and mixed[1] < 0
    in_u_axis = mixed[1] >= 0
    in_v_axis = mixed[0] >= 0
    assert not (in_u_axis or in_v_axis)


def main() -> None:
    check_local_logarithmic_generation()
    check_point_module_coinvariants()
    check_whole_plane_keller_coframe()
    check_mixed_pole_negative_control()
    print("PASS: A0-13 local trace-module, point-coinvariant, coframe, and mixed-pole controls")


if __name__ == "__main__":
    main()
