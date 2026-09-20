#!/usr/bin/env python3
"""Exact controls for the A0 frame-contraction index packet.

These checks replay the rank-one specialization, determinant order, logarithmic
trace identity, and a local equality model.  They do not identify the
parameter residue with the target A0 class and do not prove a JC2 theorem.
"""

from __future__ import annotations

import sympy as sp


tau = sp.symbols("tau")


def check_rank_one_index(mu: int) -> None:
    # A polynomial frame matrix with rank one at tau=0 and a sharp
    # determinant index mu-1.
    M = sp.diag(1, *([tau] * (mu - 1)))
    assert M.subs(tau, 0).rank() == 1
    determinant = sp.factor(M.det())
    assert sp.expand(determinant).as_powers_dict()[tau] == mu - 1

    restored = sp.simplify(M.inv() * M.diff(tau))
    assert sp.simplify(sp.trace(restored) - (mu - 1) / tau) == 0


def check_non_diagonal_rank_one_matrix() -> None:
    # Constant invertible changes of frame do not change the determinant
    # index, while a genuinely non-diagonal rank-one specialization still has
    # the same lower bound.
    C = sp.Matrix([[1, 1, 0], [0, 1, 1], [1, 0, 1]])
    M = C * sp.diag(1, tau, tau) * C.inv()
    assert M.subs(tau, 0).rank() == 1
    assert sp.factor(M.det()) == tau**2
    assert sp.simplify(sp.trace(M.inv() * M.diff(tau)) - 2 / tau) == 0


def check_trace_log_identity() -> None:
    M = sp.Matrix([[1 + tau, tau], [tau**2, tau]])
    lhs = sp.simplify(sp.trace(M.inv() * M.diff(tau)))
    rhs = sp.diff(sp.log(sp.factor(M.det())), tau)
    assert sp.simplify(lhs - rhs) == 0
    assert sp.limit(tau * lhs, tau, 0) == 1


def check_local_equality_model() -> None:
    e = 5
    M = sp.diag(1, *([tau] * (e - 1)))
    assert sp.factor(M.det()) == tau**(e - 1)
    assert sp.simplify(sp.trace(M.inv() * M.diff(tau))
                       - (e - 1) / tau) == 0


def main() -> None:
    for mu in range(2, 9):
        check_rank_one_index(mu)
    check_non_diagonal_rank_one_matrix()
    check_trace_log_identity()
    check_local_equality_model()
    print("PASS: independent A0 frame-contraction index controls")


if __name__ == "__main__":
    main()
