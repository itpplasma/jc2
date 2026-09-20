#!/usr/bin/env python3
"""Exact bounded replay for the reviewed Hamiltonian image sieve.

This checker verifies the displayed proper-power identities, both exponent
orderings, the monomial cokernel annihilators, and the automorphism control.
It does not prove a legal centralizer peel, source coverage, or JC2.
"""
from __future__ import annotations

import hashlib
import json
import platform
from pathlib import Path

import sympy as sp

x, y = sp.symbols("x y")


def J(f: sp.Expr, g: sp.Expr) -> sp.Expr:
    return sp.diff(f, x) * sp.diff(g, y) - sp.diff(f, y) * sp.diff(g, x)


def e(H: sp.Expr, f: sp.Expr) -> sp.Expr:
    return J(H, f)


def zero(expr: sp.Expr) -> bool:
    return sp.expand(expr) == 0


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def proper_power_data(u: int, v: int, r: int, s: int, alpha: int,
                      beta: int, U: sp.Expr, V: sp.Expr):
    H = x**u * y**v
    M = min(r, s)
    P = alpha * H**r + U
    Q = beta * H**s + V
    W = (alpha * r * H**(r - M) * V
         - beta * s * H**(s - M) * U)
    return H, M, P, Q, W


def check_identity(u: int, v: int, r: int, s: int, alpha: int,
                   beta: int, U: sp.Expr, V: sp.Expr) -> None:
    H, M, P, Q, W = proper_power_data(u, v, r, s, alpha, beta, U, V)
    lhs = J(P, Q)
    rhs = J(U, V) + H**(M - 1) * e(H, W)
    require(zero(lhs - rhs), f"basic identity failed for {(u, v, r, s)}")


def check_recurrence(u: int, v: int, r: int, s: int, alpha: int,
                     beta: int) -> None:
    H = x**u * y**v
    U = x - alpha * H**r
    V = y - beta * H**s
    P = alpha * H**r + U
    Q = beta * H**s + V
    require(zero(J(P, Q) - 1), "automorphism control is not Keller")
    if r > s:
        W = alpha * r * H**(r - s) * V - beta * s * U
        rhs = (alpha * r * (r - s) * H**(r - s - 1) * V * e(H, V)
               - J(W, V) + beta * s * H**(s - 1) * e(H, W))
        require(zero(rhs - beta * s), "r>s recurrence failed")
    else:
        W = alpha * r * V - beta * s * H**(s - r) * U
        rhs = (J(U, W)
               - beta * s * (s - r) * H**(s - r - 1) * U * e(H, U)
               + alpha * r * H**(r - 1) * e(H, W))
        require(zero(rhs - alpha * r), "s>r recurrence failed")


def check_cokernel_sieve(u: int, v: int, r: int, s: int,
                         alpha: int, beta: int) -> int:
    H, M, P, Q, W = proper_power_data(
        u, v, r, s, alpha, beta,
        x - alpha * (x**u * y**v)**r,
        y - beta * (x**u * y**v)**s,
    )
    D = sp.Poly(sp.expand(1 - J(P - alpha * H**r, Q - beta * H**s)), x, y)
    require(zero(1 - J(P, Q)), "control pair must be Keller")
    # D is the image e(H^(M-1)W), so every low or resonant coefficient dies.
    max_a, max_b = D.degree_list()
    checked = 0
    for a in range(max_a + 1):
        for b in range(max_b + 1):
            forbidden = a < u - 1 or b < v - 1
            if not forbidden and a >= u - 1 and b >= v - 1:
                A, B = a - u + 1, b - v + 1
                forbidden = u * B == v * A
            if forbidden:
                coeff = D.coeff_monomial(x**a * y**b)
                require(coeff == 0, "forbidden coefficient survived the image sieve")
                checked += 1
    require(zero((1 - J(P - alpha * H**r, Q - beta * H**s))
                 - H**(M - 1) * e(H, W)), "Keller bridge failed")
    return checked


def main() -> None:
    cases = [
        (1, 2, 3, 2, 2, 3),
        (2, 1, 2, 3, 3, 2),
        (2, 2, 3, 2, 2, 5),
    ]
    for u, v, r, s, alpha, beta in cases:
        U = x + y**2 + x * y
        V = x**2 + x * y + y + 1
        check_identity(u, v, r, s, alpha, beta, U, V)
        check_recurrence(u, v, r, s, alpha, beta)
    checked = 0
    for u, v, r, s, alpha, beta in cases:
        checked += check_cokernel_sieve(u, v, r, s, alpha, beta)
    result = {
        "status": "PASS_EXACT_HAMILTONIAN_IMAGE_SIEVE_CONTROLS",
        "cases": cases,
        "monomial_annihilators_checked": checked,
        "scope": "identities and automorphism controls; no legal peel or JC2",
        "python": platform.python_version(),
        "sympy": sp.__version__,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
