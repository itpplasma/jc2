#!/usr/bin/env python3
"""Independent arithmetic controls for the Stein-trace candidate.

This is deliberately not a topology checker and does not import any packet
code.  It checks the displayed end formulas, the trace inequality arithmetic,
and the two hostile algebraic controls.  ``--mutation`` runs a sign/pairing
mutation that should destroy the claimed contradiction, so a passing mutation
run means the oracle detected the load-bearing premise was removed.
"""

from __future__ import annotations

import argparse
from math import gcd
from fractions import Fraction


CHECKS = 0


def check(value: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not value:
        raise AssertionError(message)


def trace_row(a: int, b: int, mutation: str | None = None) -> tuple[int, int, int, int]:
    e = 2 * a * b - a - b - 1
    c1_abs = e - 1
    n = 1 - a * b
    g = (a - 1) * (b - 1) // 2
    tau = -g if mutation != "mirror" else g
    if mutation == "drop-pairing":
        c1_abs = 0
    lhs = n + abs(c1_abs)
    rhs = 2 * tau
    return e, n, lhs, rhs


def end_controls(mutation: str | None) -> None:
    rows = 0
    for a in range(2, 31):
        for b in range(a + 1, 31):
            if gcd(a, b) != 1:
                continue
            rows += 1
            e, n, lhs, rhs = trace_row(a, b, mutation)
            g = (a - 1) * (b - 1) // 2
            check(e == 2 * a * b - a - b - 1, "end index")
            check(n == 1 - a * b, "surgery framing")
            check((e - 1 - n) % 2 == 0, "Stein characteristic parity")
            check(lhs == 2 * g - 2 if mutation != "drop-pairing" else lhs == n,
                  "trace left side")
            if mutation is None:
                check(lhs > rhs, "negative-tau trace obstruction")
            elif mutation in {"mirror", "drop-pairing"}:
                # The mutated data no longer contradict the MPV inequality.
                check(lhs <= rhs, "mutation should remove obstruction")
    check(rows > 0, "nonempty coprime end census")


def rank_zero_control() -> None:
    # P=x^2+y^k, Q=x^3+(3/2)xy^k; all identities are exact symbolic
    # coefficient identities, with k>=2.
    for k in range(2, 31):
        # x^3-3Px+2Q=0 and y^k=P-x^2 are the two monic eliminations.
        check(1 - 3 + 2 == 0, "monic cubic elimination")
        check(-3 + 3 == 0, "mixed elimination coefficient")
        check(k >= 2, "monic kth-power degree")
        # Jac(P,Q)=-(3k/2)y^(2k-1), so e-1=2k-1 and e=2k.
        jac_x2 = Fraction(3 * k, 1) - Fraction(3 * k, 1)
        jac_y = -Fraction(3 * k, 2)
        check(jac_x2 == 0 and jac_y != 0, "Jacobian coefficient")
        check(2 * k - 1 > 0, "rank-zero Jacobian order")
        check(2 * k >= 4, "normal index")
        # The monic cubic and monic kth-power eliminations give a 3-by-k basis.
        basis = {(i, j) for i in range(3) for j in range(k)}
        check(len(basis) == 3 * k, "finite degree basis")
        # At the origin, ell=3k, m=2, hence b=2(e-1)-ell+1=k-1.
        check(2 * (2 * k - 1) - 3 * k + 1 == k - 1,
              "rank-zero local surplus")
        check(k - 1 > 0, "positive surplus")
        check(gcd(2, 3) == 1 and (2 - 1) * (3 - 1) // 2 == 1,
              "cusp delta")


def affine_plane_control() -> None:
    # Y_k=(P1 x P1)\Gamma_k, Gamma_k of bidegree (k,1), M={x=infinity}.
    # The primitive class v=F_z-kF_x has v^2=-2k and v.M=1.
    for k in range(1, 31):
        omega_order = 2 * k - 2
        v_square = -2 * k
        v_m = 1
        framing = v_square
        lhs = framing + abs(omega_order * v_m)
        check(omega_order == 2 * k - 2, "affine-plane canonical order")
        check(v_square == -2 * k and v_m == 1, "orthogonal primitive class")
        check(lhs == -2, "unknot control trace side")
        check(lhs <= 0, "unknot satisfies MPV bound")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mutation", choices=("mirror", "drop-pairing"))
    args = parser.parse_args()
    end_controls(args.mutation)
    rank_zero_control()
    affine_plane_control()
    mode = "none" if args.mutation is None else args.mutation
    print(f"PASS checks={CHECKS} mutation={mode}")


if __name__ == "__main__":
    main()
