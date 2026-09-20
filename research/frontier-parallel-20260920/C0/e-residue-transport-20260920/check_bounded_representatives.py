#!/usr/bin/env python3
"""Independent finite controls for the E bounded-representative packet.

These controls replay the dimension bookkeeping, local tame trace/residue
identities, infinity regularity, and the finite-chain Leibniz polynomialization
identity.  They do not prove the curve-level Riemann--Roch or source adapter.
"""

from __future__ import annotations

from math import comb

import sympy as sp


def check_dimension_bookkeeping() -> None:
    for g in range(2, 7):
        for s_f in range(2, 6):
            for s_i in range(1, 5):
                for mu in range(1, 7):
                    deg_z = 2 * g - 2 + s_f + mu + s_i
                    deg_a0 = deg_z - s_f
                    h0_omega_z = g - 1 + deg_z
                    h0_a0 = deg_a0 + 1 - g
                    h0_kq = g
                    h1_w = h0_omega_z - (h0_a0 - 1)
                    assert h1_w == 2 * g + s_f - 1
                    assert (h0_omega_z - mu - (h0_kq + s_i - 1)
                            == 2 * g + s_f - 2)
                    assert h1_w - 1 == 2 * g + s_f - 2
                    assert h0_a0 - h0_kq == mu + s_i - 1


def check_local_trace_residue() -> None:
    z, u, alpha = sp.symbols("z u alpha")
    for e in range(1, 7):
        dq = e * z ** (e - 1)
        # The complete finite bound is k >= 1-2e.  In the negative
        # principal part only k=-e can survive the tame trace.
        for k in range(1 - 2 * e, 0):
            trace = e * u ** (k // e) if k % e == 0 else 0
            residue = e if k == -e else 0
            assert sp.expand(trace - residue / u) == 0
            q_times_residue = sp.residue((alpha + z ** e)
                                         * z ** k * dq, z, 0)
            assert sp.simplify(q_times_residue - alpha * residue) == 0

        # At a q-pole q=z^{-m}, the complete bound f=O(z^(2m+1))
        # makes both f*dq and q*f*dq regular.
        for m in range(1, 6):
            f = z ** (2 * m + 1)
            q = z ** (-m)
            pole_dq = sp.diff(q, z)
            assert sp.expand(f * pole_dq).as_coeff_exponent(z)[1] >= 0
            assert sp.expand(q * f * pole_dq).as_coeff_exponent(z)[1] >= 0


def check_bound_sensitivity() -> None:
    z = sp.symbols("z")
    # One order beyond the finite bound creates an extra q-weighted residue,
    # so the moment identity is genuinely tied to v(f)>=1-2e.
    e, alpha = 2, sp.symbols("alpha")
    dq = e * z ** (e - 1)
    too_polar = z ** (-2 * e)
    assert sp.residue((alpha + z ** e) * too_polar * dq, z, 0) != 0

    # At a q-pole, lowering the infinity bound by one creates a pole in
    # q*f*dq for m=1, exactly the term excluded by the complete F-space.
    q = z ** -1
    f = z ** 2
    assert sp.residue(q * f * sp.diff(q, z), z, 0) != 0


def check_finite_chain_leibniz() -> None:
    n = 6
    s = sp.symbols("s0:" + str(n + 1))
    f = sp.symbols("f0:" + str(n + 2))
    a = sp.symbols("a0:" + str(n + 1))

    def d0(expr):
        # Formal D0 action: D0(s_j)=s_{j+1}, D0(f_j)=f_{j+1},
        # D0(a_j) is not needed in the coefficient identity.
        out = 0
        for j, sj in enumerate(s):
            if sj in expr.free_symbols:
                out += sp.diff(expr, sj) * (s[j + 1] if j + 1 < len(s) else 0)
        for j, fj in enumerate(f):
            if fj in expr.free_symbols:
                out += sp.diff(expr, fj) * f[j + 1]
        return sp.expand(out)

    def dq(expr):
        return sp.expand(expr)

    for j in range(n):
        F_j = sum(comb(j, ell) * s[j - ell] * f[ell]
                  for ell in range(j + 1))
        F_next = sum(comb(j + 1, ell) * s[j + 1 - ell] * f[ell]
                      for ell in range(j + 2))
        A_j = sum(comb(j, ell) * s[j - ell] * a[ell]
                  for ell in range(j + 1))
        # The chain identity is checked after replacing D0(f_l) by
        # f_(l+1)+Dq(a_l); the Dq terms are formal and commute with s(P).
        lhs = d0(F_j) + sum(comb(j, ell) * s[j - ell] * a[ell]
                            for ell in range(j + 1))
        # This is the coefficient-level Pascal identity; the second summand
        # records the common Dq factor.
        assert sp.expand(lhs - F_next - A_j) == 0


def main() -> None:
    check_dimension_bookkeeping()
    check_local_trace_residue()
    check_bound_sensitivity()
    check_finite_chain_leibniz()
    print("PASS: independent E bounded-representative controls")


if __name__ == "__main__":
    main()
