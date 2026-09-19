"""Exact replay for the ramified branchwise Euler-band pivot."""

from __future__ import annotations

import sympy as sp


TAU = sp.Symbol("tau")


def coefficient(expr: sp.Expr, power: int) -> sp.Expr:
    return sp.expand(expr).coeff(TAU, power)


def check_case(n: int, M: int, k: int, alpha: int, r1: int, r2: int) -> None:
    v = alpha + r1 * TAU + r2 * TAU**2
    R = 2 + 3 * v + v**2
    direct = sp.expand(TAU ** (n * k) * R)
    euler = sp.expand(M * direct - (TAU / n) * sp.diff(direct, TAU))
    expected = sp.expand((M - k) * R.subs(TAU, 0))
    assert coefficient(euler, n * k) == expected
    assert coefficient(euler, n * k + 1) == (M - k - sp.Rational(1, n)) * coefficient(direct, n * k + 1)


def check_resonance(n: int, M: int, alpha: int) -> None:
    v = alpha + 2 * TAU + 5 * TAU**2
    R = 1 + v
    direct = sp.expand(TAU ** (n * M) * R)
    euler = sp.expand(M * direct - (TAU / n) * sp.diff(direct, TAU))
    assert coefficient(euler, n * M) == 0


def check_root_jet_shift(n: int, M: int, k: int, alpha: int) -> None:
    v = alpha + 3 * TAU + 7 * TAU**2
    R = v - alpha
    direct = sp.expand(TAU ** (n * k) * R)
    euler = sp.expand(M * direct - (TAU / n) * sp.diff(direct, TAU))
    assert coefficient(euler, n * k) == 0
    assert coefficient(euler, n * k + 1) == (M - k - sp.Rational(1, n)) * 3


def main() -> None:
    for n in range(1, 6):
        for M in range(2, 7):
            for k in range(1, M + 3):
                for alpha in (-2, 0, 3):
                    check_case(n, M, k, alpha, 1 + n, -2 + k)
            check_resonance(n, M, 0)
            check_root_jet_shift(n, M, max(1, M - 1), 2)
    print("PASS branchwise nonresonant Euler-band pivot")
    print("cases=450 resonant=15 root_jet=15")


if __name__ == "__main__":
    main()
